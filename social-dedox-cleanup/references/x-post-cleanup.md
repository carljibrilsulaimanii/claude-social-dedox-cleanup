# X post cleanup

Delete a chosen set of the person's own posts, replies and reposts, without touching the
rest. Order: archive → triage → review → approval → deletion → verification.

## 1. Archive

Request it (see `platforms.md`), download it when the email arrives, and save the zip in
the person's own folder. Extract it to a new, empty folder. The posts are in
`data/tweets.js`. Keep the zip: it's the backup of everything that gets deleted.

## 2. Triage

```
python -I scripts/x_archive_triage.py <extracted>/data/tweets.js data.json
```

It reads every post, expands t.co links, labels each one `post`, `reply` or `repost`, and
keeps those that match a keyword list:

- **Strong** terms (names of politicians, parties, elections, hot-button issues): a match
  is very likely the kind of post the person wants gone.
- **Weak** terms (president, cops, taxes, masks): often political, often not.

Output fields per post: `i` id, `d` date, `k` kind, `t` text, `s` strong matches,
`w` weak matches. Tune the lists for the person's worry (political, profanity, an old
employer, an ex): `--strong`/`--weak` take a regex, `--terms terms.json` takes
`{"strong": "...", "weak": "..."}`. The default lists cover national US politics only:
add the person's governor, senators, mayor and local candidates to the strong list, or
those posts are missed.

## 3. Review

Show the list in a page the person can use, with search, year, type and status filters
and a tick per post. Default rule:

- A post with a **strong** match is deleted unless the person ticks it to keep.
- A post with only **weak** matches is kept unless the person ticks it to delete.

Save the decisions as `{keep: [ids], del: [ids]}`. If the person asks Claude to review,
read every post, keep business, family and plainly non-political posts, add clearly
political weak-only posts, and show the counts and examples before they approve. Final
delete list = strong ids − keep + del. Report the count by type.

## 4. Approval

Show the final count and a sample, and get an explicit yes for that list. Save it as
`delete-list.json`.

## 5. Deletion

Deleting through X's own page script is the practical route for hundreds or thousands of
posts; doing it by clicks takes days. It runs **in the person's own signed-in x.com tab**,
on **their own posts**, only after their explicit approval of the list. Explain that it
uses X's internal web API, which X can change, and that heavy use can rate-limit the
account for a while. Offer clicking by hand or a third-party deletion service as the
alternatives.

Paste the IDs in batches (e.g. 500 at a time) into `X.ids`, then call `X.run()`, and poll
`X.i`, `X.done.length`, `X.fail` and `X.stopReason` every few minutes.

```js
// Setup: reads the current DeleteTweet query id and the web app's public bearer token
const src = [...document.scripts].map(s => s.src).find(s => /main\.[^/]*\.js/.test(s));
const code = await fetch(src).then(r => r.text());
const X = window.__xdel = {
  q: code.match(/queryId:"([^"]+)",operationName:"DeleteTweet"/)[1],
  b: code.match(/"(AAAAAAAAAAAAAAAAAAAAA[^"]+)"/)[1],
  ids: [], done: [], fail: [], log: [], i: 0, running: false, stopReason: null
};
X.del1 = async (id) => {
  const ct = (document.cookie.match(/(?:^|; )ct0=([^;]+)/) || [])[1];   // CSRF token
  const r = await fetch('/i/api/graphql/' + X.q + '/DeleteTweet', {
    method: 'POST', credentials: 'include',
    headers: { 'authorization': 'Bearer ' + X.b, 'x-csrf-token': ct,
               'content-type': 'application/json', 'x-twitter-active-user': 'yes',
               'x-twitter-auth-type': 'OAuth2Session' },
    body: JSON.stringify({ variables: { tweet_id: id, dark_request: false }, queryId: X.q })
  });
  let j = null; try { j = await r.json(); } catch (e) {}
  return { s: r.status, ok: !!(j && j.data && j.data.delete_tweet),
           err: j && j.errors ? j.errors.map(e => e.message).join('; ').slice(0, 120) : null };
};
const sleep = ms => new Promise(r => setTimeout(r, ms));
X.run = async () => {
  if (X.running) return; X.running = true; X.stopReason = null;
  while (X.i < X.ids.length && X.running) {
    const id = X.ids[X.i]; let res;
    try { res = await X.del1(id); } catch (e) { res = { s: 0, err: String(e).slice(0, 80) }; }
    if (res.s === 429) { await sleep(16 * 60 * 1000); continue; }          // rate limit: wait, retry same id
    if (res.s === 401 || res.s === 403) { X.stopReason = 'auth ' + res.s; break; }  // signed out: stop
    if (res.ok && !res.err) { X.done.push(id); X.log.push([id, new Date().toISOString()]); }
    else X.fail.push([id, res.s, res.err]);
    X.i++; await sleep(4000 + Math.random() * 1500);                       // 4-5.5 s per post
  }
  X.running = false;
};
'ready'
```

Notes:
- Pacing faster than about 4 s per post triggered a rate limit after roughly 200
  deletions in practice. At 4–5.5 s it ran through more than 2,000 without one.
- After each batch, copy `X.log` out and append it to a `deleted-log.tsv` (id, UTC time)
  in the person's folder. The tab's memory is lost if it reloads.
- Retry `X.fail` once at the end. A 5xx is usually temporary; "not found" means it was
  already gone.
- Reposts and replies delete the same way.

## 6. Verification

- Every ID in `delete-list.json` should be in `deleted-log.tsv`; report any missing.
- Open three deleted posts signed out: each should say the page doesn't exist.
- Open one or two kept posts: they should still be there.
- Tell the person the archive zip is the only remaining copy of the deleted posts, and
  that copies others made (quotes, screenshots, archive.org) aren't affected.
- Unprotect the account only if and when they want to.
