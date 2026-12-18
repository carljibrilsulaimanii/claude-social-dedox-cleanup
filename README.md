<!--
  README.md -- claude-social-dedox-cleanup
  Author:  Jibril Sulaiman (with Claude Code)
  Date:    2026-12-18
  What:    A Claude Code skill that separates your personal social media handles from your
           real name and professional profile, and cleans up what's already out there.
  Why:     Before a job search, anyone with your resume can usually reach your personal
           accounts in two or three clicks: a link page, an old username, a shared photo.
-->

# Social de-dox cleanup skill for Claude Code

A Claude Code skill, [`social-dedox-cleanup`](social-dedox-cleanup/SKILL.md), that makes
sure someone who starts from your **name** (your resume, LinkedIn, website or a Google
search) can't follow links to your **personal handles**, and that your personal accounts
don't lead back to your name. You decide which accounts stay public; the skill cuts the
links between the two sides.

## Why it exists

Recruiters, clients and strangers rarely find personal accounts by searching for them.
They follow a trail:

- an old GitHub, Medium or Salesforce profile whose username *is* your handle,
- a professional link page with one personal link left on it,
- a personal link page that still shows your full name and website,
- the same headshot on both sides, or a connected X account baked into a profile,
- a Wikipedia draft, a forum signature, a people-search listing.

Each one is a small fix. Finding them all, fixing them in the right order and proving
they're fixed signed out is the work this skill organizes.

## What it does

1. **Intake:** your name-side profiles, your handles, which accounts stay public, and
   what worries you most.
2. **Maps every path** from name to handle and back, checked signed out, as a visual map
   plus a checklist.
3. **Cuts the links**, highest-traffic first: renames old accounts, edits bios and link
   pages, disconnects linked accounts, swaps shared photos.
4. **Cleans content:** finds political or risky posts in your X archive for you to
   approve, deletes only the approved ones and logs each one; rewrites old git history;
   removes Wikipedia drafts and user pages.
5. **Hands people-search listings** to a data-broker removal skill and tracks them.
6. **Verifies and rechecks** signed out, and tells you what's cut, what's left and why.

Recipes cover GitHub, X, Medium, SlideShare, Salesforce Trailblazer, Linktree, Bluesky,
Crunchbase, Facebook, Instagram, TikTok, YouTube, Wikipedia and Google.

## Not a background check

The skill only runs when it has **both** sides, from the person themselves (or from
someone they asked to do it for them):

- their **name** with at least one professional profile, resume or website, **and**
- their **personal handles**, listed.

It connects dots the person already handed over and never goes looking for new ones.
Given only a name or LinkedIn, it refuses: that would be a background check. Given only a
handle, it refuses: that would be unmasking someone. It checks only the accounts on the
intake list, never searches for accounts it wasn't given, and no stated reason overrides
this.

## What it won't do

- Type your passwords or codes, or get past CAPTCHAs. You sign in; it waits.
- Delete or change anything public without showing you the exact change and getting a
  yes, or delete anything without a backup.
- Act on anyone else's accounts or try to identify anyone.
- Promise something is gone from the internet. It tells you what was removed and what
  can't be (screenshots, archives, other people's copies).

If you're being doxxed or harassed right now, start with a doxxing-response guide; come
back to this afterwards.

## Install

1. Copy the `social-dedox-cleanup` folder into your Claude Code skills folder:
   - Windows: `%USERPROFILE%\.claude\skills\`
   - macOS / Linux: `~/.claude/skills/`
2. Start Claude Code and say something like "de-dox my socials before my job search" or
   "can a recruiter find my TikTok from my LinkedIn?".

Works best with Claude in Chrome connected to your own browser profile, so Claude can open
settings pages after you sign in. Python 3 (standard library only) runs the update check
and the X archive triage.

## Files

| File | What it is |
|---|---|
| [`SKILL.md`](social-dedox-cleanup/SKILL.md) | The procedure and hard rules |
| [`references/checks.md`](social-dedox-cleanup/references/checks.md) | Signed-out check commands (Bash and PowerShell) |
| [`references/platforms.md`](social-dedox-cleanup/references/platforms.md) | Per-platform recipes |
| [`references/x-post-cleanup.md`](social-dedox-cleanup/references/x-post-cleanup.md) | X archive → review → approved deletion |
| [`scripts/x_archive_triage.py`](social-dedox-cleanup/scripts/x_archive_triage.py) | Finds matching posts in an X archive |
| [`scripts/check_updates.py`](social-dedox-cleanup/scripts/check_updates.py) | Daily check against this repo |

Built by [Jibril Sulaiman](https://github.com/carljibrilsulaimanii).
