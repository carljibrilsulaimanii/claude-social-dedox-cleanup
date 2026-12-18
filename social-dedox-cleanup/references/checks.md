# Signed-out checks

Run these from a shell with no cookies, so you see what a stranger sees. Replace the
placeholders first:

| Placeholder | Meaning |
|---|---|
| `<NAME>` | The full name, e.g. `Jane Q Example` |
| `<HANDLES>` | Personal handles and old usernames, joined with `|`, e.g. `janeparty|oldjane99` |
| `<PRO_ID>` | Professional usernames that are fine to show, e.g. `janeqexample` |

A browser user agent matters: several sites return an empty page or 403 to plain `curl`.

## Bash

```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"
PAT="<HANDLES>|<PRO_ID>|<NAME>"

# One page: status, final URL, and which names/handles appear on it
chk(){ code=$(curl -sL -A "$UA" -m 20 -o page.tmp -w "%{http_code} %{url_effective}" "$1")
       echo "$code :: $(grep -oiE "$PAT" page.tmp | tr A-Z a-z | sort | uniq -c | tr '\n' ' ')"; }

for u in https://example.com https://linktr.ee/<PRO_ID> https://github.com/<old_handle>; do
  echo "## $u"; chk "$u"; done
```

Read the result per page:
- **Name side** (website, LinkedIn-linked pages, professional link page, work profiles):
  any handle in the hit list is an open path.
- **Handle side** (personal link page, social profiles): the name, employer or website
  in the hit list is an open path.
- **Old addresses** (renamed accounts): want `404`, or a page with no profile data.
  A `200` that redirects to the new username is still a path.

### Link pages (Linktree and similar)

```bash
curl -sL -A "$UA" https://linktr.ee/<username> | grep -oE '"url":"[^"]+"' | sort -u
```

Every URL listed is a link a visitor can click. Look for the other side's accounts, the
same headshot folder, and anything with a handle in the address.

### Bluesky (public API, no sign-in)

```bash
curl -s "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=<handle>.bsky.social"
```

Check `displayName`, `description` and the avatar.

### Hidden profile data (schema, rel=me)

Profiles often keep old usernames in data visitors don't see but search engines read:

```bash
curl -sL -A "$UA" "https://medium.com/@<new_username>?r=$RANDOM" > m.tmp
grep -oiE '.{0,50}(<HANDLES>).{0,30}' m.tmp     # leftovers in JSON-LD @id, url, twitterScreenName
grep -oE 'rel="me" href="[^"]+"' m.tmp            # linked social accounts
grep -oE '<script type="application/ld\+json">.{0,600}' m.tmp
```

Medium in particular can keep the old `@id` and old bio in its JSON-LD for a while after
a rename, even after the visible bio changes. Record it and recheck later.

### GitHub (public API)

```bash
curl -s https://api.github.com/users/<username>          # name, bio, blog, location
curl -s "https://api.github.com/users/<username>/repos?per_page=100"
curl -s -o /dev/null -w "%{http_code}\n" https://api.github.com/users/<old_username>
```

### Wikipedia

```bash
curl -s -A "dedox-check/1.0" "https://en.wikipedia.org/w/api.php?action=query&titles=User:<user>|User_talk:<user>|Draft:<Page_title>&format=json"
```

A `"missing"` key on a page means it's deleted. A 429 means slow down and retry later.

## PowerShell

```powershell
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36'
$Pat = '<HANDLES>|<PRO_ID>|<NAME>'
function Test-Page($Url) {
  try { $r = Invoke-WebRequest -Uri $Url -UserAgent $UA -UseBasicParsing -TimeoutSec 20
        $hits = [regex]::Matches($r.Content, $Pat, 'IgnoreCase') | ForEach-Object { $_.Value.ToLower() } |
                Group-Object | ForEach-Object { "$($_.Count)x $($_.Name)" }
        "{0} {1} :: {2}" -f $r.StatusCode, $Url, ($hits -join ', ') }
  catch { "{0} {1}" -f $_.Exception.Response.StatusCode.value__, $Url }
}
'https://example.com', 'https://linktr.ee/<PRO_ID>' | ForEach-Object { Test-Page $_ }

# Link-page URLs
(Invoke-WebRequest https://linktr.ee/<username> -UserAgent $UA -UseBasicParsing).Content |
  Select-String '"url":"[^"]+"' -AllMatches | ForEach-Object { $_.Matches.Value } | Sort-Object -Unique
```

## Search engines

These searches test whether the **listed** handles can be reached from the name. They
are not a hunt for other accounts: report only whether a listed handle or listed page
appears. If a result looks like an unlisted account of theirs, say only that and ask the
subject; don't open or follow it (SKILL.md rule 0).

Run these as web searches (and once in a private browser window, since results differ):

- `"<NAME>" <handle>` for each handle
- `<handle>` alone for each handle
- `"<NAME>" instagram OR tiktok OR twitter`
- `"<NAME>"` and the first two pages of results

A cached result for a page that is now 404 drops out on its own; Google's "Refresh
outdated content" tool speeds it up.

## Images

Run a reverse image search (Google Lens) on the professional headshot and on each
personal profile photo. A match across the two sides is a path; the fix is a different
photo on one side.

## Recording results

Keep one row per node: URL, date checked, status, what was found, open or cut. On a
recheck, diff against the last run and report only what changed plus what is still open.
