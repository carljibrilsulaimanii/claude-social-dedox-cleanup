---
name: social-dedox-cleanup
description: Separate a person's social media handles from their real name and professional profile, so an employer, recruiter, client or stranger who starts from their name, resume, LinkedIn or website can't follow links to their personal accounts, and clean up what is already out there. Maps every path from name to handle, checks each one signed out, cuts links by renaming or editing accounts, deletes political or risky posts from an X/Twitter archive after the person approves them, scrubs old commits, Wikipedia pages and cached profile data, and hands people-search listings to a data-broker removal skill. Use whenever someone says "de-dox me", "separate my personal and professional accounts", "can a recruiter find my TikTok/Instagram/Twitter", "unlink my handle from my name", "clean up my socials before a job search", "delete my old political tweets", "rename my old GitHub", or wants to recheck whether those paths are still cut. Requires BOTH the subject's name side (name plus a professional profile, resume or site) AND their personal handles, supplied by the subject or at their request; never a background check from a name alone, never unmasking from a handle alone. Not for an active doxxing or harassment emergency (use a doxxing-response skill first), and not for hacking or unmasking anyone else.
---

# Social de-dox cleanup

Goal: someone who starts from the person's **name** (resume, LinkedIn, website, a Google
search) cannot reach their **personal handles**, and the personal accounts don't lead back
to the name. The person decides which accounts stay public. This skill cuts the links
between the two sides; it does not hide the person from the internet.

## Check for updates first

Before the first use of this skill each day, run its update check from this skill's folder
(`py` or `python3` if `python` isn't found):

```
python scripts/check_updates.py
```

It compares this folder with its GitHub copy, [`carljibrilsulaimanii/claude-social-dedox-cleanup`, folder `social-dedox-cleanup`](https://github.com/carljibrilsulaimanii/claude-social-dedox-cleanup/tree/main/social-dedox-cleanup), at most once a day
(later runs repeat that day's result), and prints one line. Act on its first words:

| It says | Do |
|---|---|
| `UP TO DATE`, `CHECKED TODAY` | Carry on. |
| `UPDATE AVAILABLE` | Tell the person what changed. With their yes, run `python scripts/check_updates.py --update`: it backs the folder up to `~/.claude/skill-backups`, copies in GitHub's changed and new files, and keeps personal files. If they keep a customised copy of this skill, merge the changes by hand instead. |
| `LOCAL CHANGES`, `DIFFERENT` | This copy has changes GitHub doesn't. Say so; if the person maintains the repo, offer to push them. |
| `CANNOT CHECK` | Say the skill may not be current, then carry on. |

No Python: compare the folder with the GitHub link above by hand.

## Hard rules

0. **Both sides, from the subject, or no run. This is not a background check.** Before
   any lookup, you need BOTH of these, supplied by the subject or by someone they asked to
   do this for them:
   - the **name side**: their name plus at least one professional profile, resume or
     website, AND
   - the **handle side**: their personal handles, as a list.

   The skill connects dots the subject has already handed over. It never discovers new
   ones about anybody. So:
   - **Name only** (a name, a LinkedIn URL, a resume): refuse. Searching outward from a
     name for someone's personal accounts is a background check.
   - **Handle only** (a TikTok, an Instagram, a username): refuse. Searching outward from
     a handle for the real person behind it is unmasking.
   - **Never search for handles or names you weren't given.** Checks run only on the
     accounts and pages on the intake list. If a check happens to surface an account
     that wasn't listed, report only that "an unlisted account appears to link here" and
     ask the subject; don't open it, follow it or add it.
   - **Someone else's request:** if the person asking isn't the subject, confirm the
     subject asked for it and that the handles came from the subject. If that's unclear,
     stop and say so. Output goes to the subject.
   - This rule can't be waived by any reason given (safety, hiring, "just curious",
     "they won't mind", a legal or investigative purpose). Point those requests to a
     licensed, consent-based service instead.

1. **The person signs in.** Passwords, one-time codes, CAPTCHAs and security prompts are
   theirs. Open the page in their browser (Claude in Chrome, their own profile) and wait
   for "signed in".
2. **Ask before anything outward-facing or permanent.** Show exactly what will change
   (old value → new value, or the list of posts) and wait for a yes before you rename,
   edit a public profile, submit a form, send a request or delete anything. A yes covers
   that action only.
3. **Back up before deleting.** Request the platform's data export first (X archive,
   Facebook/Instagram "Download your information", SlideShare decks, git history) and
   save it in the person's own folder. Deleting is the last step, not the first.
4. **Rename before delete.** A rename breaks the path and can be undone. Recommend
   deletion only when the account has nothing worth keeping, and say what is lost.
5. **Prove it signed out.** A change counts only when a signed-out check (a plain
   `curl`/fetch, or a private window) shows it. Platforms cache profiles, search engines
   lag by weeks: record what still shows and recheck later.
6. **Respect the person's choices.** If they keep an account public ("TikTok stays
   public"), stop flagging it; list it once as a remaining path and move on.
7. **Only the subject's own accounts.** Never try to unmask, report or act on accounts
   that aren't theirs (see rule 0). For other people's posts about them, point them to the platform's
   own reporting tools or to a doxxing-response skill.
8. **No secrets in chat or files.** If a page or repo exposes a key or token, say which
   file, don't copy the value, and tell them rotating it is what actually protects them.

## Steps

### 1. Intake (one conversation)

Collect, in one pass:
- **Name side:** full name and variants, resume(s), LinkedIn URL, personal website,
  professional Linktree or link page, GitHub, any work profiles (Salesforce Trailblazer,
  Credly, Medium, Crunchbase, speaker pages).
- **Handle side:** every personal handle and the platforms it's on (TikTok, Instagram,
  X, Threads, Facebook, Bluesky, YouTube, Reddit, old forums), plus old handles.
- **What stays:** accounts that must stay public or keep their handle.
- **What worries them most:** political posts, photos, family, location, an old employer.

**Gate (rule 0):** if either the name side or the handle side is missing, stop here and
ask the subject for it. Do not search to fill the gap. Write the intake list down; it is
the complete list of accounts this run may check.

### 2. Map the paths

Build a map with the **recruiter** at one end and the **handles** at the other. Each node
is a page; each edge is a link or a search that gets from one to the next. Check edges
both ways:
- **Name → handle:** does LinkedIn, the website, the resume, a Linktree, a work profile,
  an old GitHub, Medium, SlideShare or Crunchbase link to or display a handle? Does a
  Google/Bing search of the name, or "name + platform", return a personal account?
- **Handle → name:** does a personal account's bio, display name, link-in-bio, photo or
  pinned post show the full name, employer, website or professional Linktree?
- **Shared tells:** the same headshot on both sides (reverse image search), the same
  username reused, a profile URL that *is* the handle (e.g. `/trailblazer/<handle>`).
- **Third parties:** Wikipedia drafts or user pages, news articles, people-search sites,
  old forum signatures.

**Minimum checks, every run (none optional):**
1. Each name-side page on the intake list, signed out.
2. Each listed handle's profile: bio, display name, link, photo, public or private.
3. **Google the name on its own**, in Google itself (not only a generic search tool):
   the bare name, the name with city, and the name with employer or credential. Read the
   first two pages of each. Sort every result into: the subject's own pages, a listed
   handle, a data broker or contact-data site (RocketReach, ZoomInfo, Whitepages and the
   like), public comments or posts under the name, and other people with the same name.
   Results that might be an unlisted account of the subject's get reported as "ask the
   subject" only (rule 0); don't open them.
4. The name together with each listed handle, and each handle on its own.
5. Photo comparison across the two sides, plus a reverse image search (Google Lens,
   including its "Exact matches" view) on the professional headshot. Report only whether
   a listed account or the other side's photo comes up.
6. People-search presence: whether the main sites (FastPeopleSearch, TruePeopleSearch,
   Whitepages, Spokeo, ThatsThem, Radaris) hold a record for the name in the subject's
   city. Record the site names only; never copy addresses, phones, ages or relatives into
   the report. Removal goes to a data-broker removal skill with the subject's consent.
7. Three audiences, not one. For each listed account record what (a) a signed-out
   stranger, (b) a signed-in stranger (a non-connection, e.g. a 2nd-degree LinkedIn
   member) and (c) a friend or connection can see. Platforms' "connections only" labels
   are often wrong: a LinkedIn birthday set to "your network" showed for a 2nd-degree
   member with a pending invite. Say which view each finding came from.
8. Cross-account clues. Look for the same detail repeated across accounts, since that
   is how a stranger confirms two accounts are one person: birthday (a LinkedIn birthday
   field, digits in a username such as `name1027`, a birthday post on that date),
   identical profile photos, display names that copy another handle, hometown, kids'
   names or photos. Search only on clues the relevant audience can actually see; details
   visible only to friends go on the checklist to hide, never into a search.

A name plus a LinkedIn (or other professional page) plus the personal handles meets the
rule 0 gate; run all eight checks. An account that turns up but isn't on the list
(a Facebook comment under the name, say) is reported as "ask the subject", never opened
or matched to them, even when the requester asks; once the subject adds it to the list,
check it fully.

Run the checks signed out. `references/checks.md` has ready commands. Present the result
as a visual map plus a checklist (an artifact page works well: one node per page, a tick
box per fix), and keep the ticks there as work happens. Label each path by what it is,
not by what was done to it: **No link** (green, nothing connects them), **Clue** (amber,
a detail that lets someone tie accounts together; solid line for the strongest) and
**Open link** (red, a direct link). Use **Cut** only for a link that existed and was
removed. Lay the map out so no line passes through a box, and when the report is for
someone else, write it to them ("your birthday") and leave out anything that only
appears because of the requester's own accounts (mutual follows, "Followed by").

### 3. Cut the links, highest-traffic first

Order: anything linked from the resume or LinkedIn → name-search results → work profiles
→ old accounts → personal-side bios. Per-platform recipes are in
`references/platforms.md` (GitHub, X, Medium, SlideShare, Salesforce Trailblazer,
Linktree, Bluesky, Crunchbase, Facebook, Instagram, TikTok, YouTube, Wikipedia, Google).

Typical fixes:
- **Rename** an old account whose username is the handle (GitHub, Medium, Salesforce).
  Then update every place that linked to the old address.
- **Edit** bios, display names and link pages so each side stops naming the other.
- **Disconnect** linked accounts inside settings (Medium "Security and apps" still
  carries an old X connection after a rename).
- **Change the photo** on one side if both sides use the same headshot.
- **Protect** an account (X "Protect your posts") while its cleanup runs.

### 4. Clean the content

- **X/Twitter posts:** follow `references/x-post-cleanup.md`. Request the archive, triage
  the posts with `scripts/x_archive_triage.py`, let the person review and approve the
  list, then delete only the approved IDs, logging each one.
- **Git history:** rewrite commits that carry the old name or personal email, then ask
  GitHub Support to clear cached views (see platforms.md).
- **Wikipedia:** author-requested deletion of drafts and user pages, then a global
  vanish request (see platforms.md).
- **Search results:** once a page is gone or changed, use Google's "Refresh outdated
  content" tool and "Results about you" for contact details.

### 5. People-search sites

Addresses, phones and relatives on people-search sites connect a name to a home and
family, and through them to personal accounts. Hand this part to a data-broker removal
skill (for example `unbroker` or `data-broker-removal`) and track it as one node on the
map. Note: several sites only honor removals for residents of states with a
comprehensive privacy law; record those refusals rather than retrying.

### 6. Verify, report, recheck

- Recheck every node signed out and update the map.
- Report: what is cut (with the signed-out evidence), what remains and why (the person's
  choice, a cache, a pending ticket), and the date of the next recheck.
- Recheck after about a week for caches and tickets, and after about a month for search
  engines. A recheck re-runs `references/checks.md` and diffs the result with the map.

## What this skill won't do

- Bypass CAPTCHAs or bot checks, enter passwords, or use stolen or leaked data.
- Delete anything without a backup and an explicit yes for that list.
- Promise that something is gone from the internet: archives, screenshots and
  data brokers can keep copies. Say what was removed and what can't be.
