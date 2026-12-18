# Platform recipes

Menu labels change; if a label below is gone, look for the nearest equivalent and tell
the person what you clicked. Every change here is outward-facing: show the old and new
values and get a yes first. The person signs in.

## GitHub

- **Rename an old account** whose username is a handle: Settings → Account → Change
  username. The old profile address returns 404, but GitHub keeps redirecting old links to
  individual repos to the new name until someone claims the old username. Repos, issues
  and stars stay.
- **Profile:** the name, bio, blog and location fields stay after a rename. Change them
  if the account shouldn't show the real name.
- **Commit history:** old commits keep whatever name and email they were made with. To
  remove an old name or personal email from a repo:
  1. Back up the repo (`git clone --mirror`).
  2. Rewrite with `git filter-repo --mailmap mailmap.txt`, mapping the old identity to the
     GitHub no-reply address (`<id>+<username>@users.noreply.github.com`).
  3. Force-push every branch and tag. Tell the person this rewrites history for anyone
     who cloned it.
  4. GitHub still serves old commits to anyone with their exact SHA, and caches them in
     pull requests and forks. Open a GitHub Support ticket asking them to clear cached
     views for the listed repos (their support assistant offers "Clear cached views";
     it takes one repo per request, so name the others in a comment).
- **Going forward:** set `git config user.email <no-reply address>` in each repo, and turn
  on "Keep my email addresses private" and "Block command line pushes that expose my
  email" in Settings → Emails.
- **Old bootcamp or class repos** often hold hardcoded API keys (Twitter, Google Maps,
  database URLs) and committed `.env` files. Search them; if a key is there, tell the
  person to revoke it at the provider. Making the repo private hides it but doesn't revoke
  it.

## X (Twitter)

- **Protect posts** first (Settings → Privacy and safety → Audience → Protect your
  posts). Strangers then see the profile but no posts while the cleanup runs.
- **Request the archive** (Settings → Your account → Download an archive of your data).
  It needs the password and a code sent to the account's email or phone. It usually
  arrives within a day, and the download link expires after about a week.
- **Bio and links:** check the bio, location, website field and pinned post.
- Post deletion: see `x-post-cleanup.md`.

## Medium

- **Rename:** Settings → Account → Username and subdomain. The old address shows an
  empty page afterwards.
- **Connected accounts:** Settings → Security and apps. An old X connection survives a
  rename and keeps a `rel="me"` link to the old X handle on the profile; choose
  Disconnect X.
- **Bio:** Settings → Profile information → Short bio (160 characters).
- **Cached data:** the profile's JSON-LD can keep the old `@id`, username and bio for a
  while after both changes. Recheck after a week or two; if it stays, ask Medium support
  to refresh it.

## SlideShare

- Download each deck first (or confirm the person has the originals).
- Delete the decks or the account (account settings). The old profile address then shows
  an empty profile.

## Salesforce Trailblazer

- The profile URL is a username (`/trailblazer/<username>`). Change it in the profile
  settings; the old address returns 404.
- Update every place that links to it: LinkedIn "Licenses & certifications" credential
  URLs, link pages, resumes and websites.
- Check the profile title: it may still show an old employer.

## Linktree and other link pages

- On the **personal** page: remove the full name, website, professional links and any
  photo used on the professional side.
- On the **professional** page: remove links to personal accounts, and check each link's
  address for a handle (a badge URL, a Drive folder owned by a handle-named account).
- Shared Drive folders show the owner's account name. If the owner is a handle-named
  account, copy the folder to a professional account, share the copy, and stop sharing
  the old one.

## Bluesky

- Edit profile: display name, description and avatar. Remove a link to the personal link
  page if the person wants the account separate.
- Check with the public API (see `checks.md`).

## Crunchbase

- Edit the person profile (claim it if needed). Remove social links that point to
  personal handles, especially dead ones.

## Facebook

- Check the profile signed out (a private window). Ideally it shows "This content isn't
  available right now".
- Public comments on news pages stay visible under the name and can show up in Google;
  the person can delete them from Activity log.

## Instagram and TikTok

- Check the bio, display name, link-in-bio and profile photo signed out. Remove the full
  name, employer and website if the account should stay separate.
- If the person keeps the account public by choice, record that and stop flagging it.
- Before deleting posts, use the platform's "Download your information".

## YouTube

- The channel **name** and the **@handle** are separate settings (YouTube Studio →
  Customization → Basic info). A channel named after the person with a personal handle
  ties the two together.
- The channel description and links show on the About page signed out.

## Wikipedia

- **Draft you created:** add `{{db-g7}}` at the top of the draft (author requests
  deletion). The talk page usually goes with it (G8).
- **Your user page:** add `{{db-u1}}` at the top (user requests deletion of their own
  user page). User talk pages are normally blanked, not deleted.
- **The account itself:** Special:GlobalVanishRequest renames the account to a random
  name on all Wikimedia sites. It needs the person signed in, and a steward approves it
  by email later. Don't create a new account to write about the person afterwards.
- Older revisions and other users' talk pages may still mention the handle; a request on
  the relevant talk page or to oversight is the only route, and it isn't guaranteed.

## Google

- **Refresh outdated content** (search.google.com/search-console/remove-outdated-content):
  for a page that changed or is gone but still shows in results.
- **Results about you** (in the Google app or account settings): requests removal of
  results that show the person's phone, home address or email.
- Results catch up over days to weeks; recheck rather than resubmitting.

## People-search sites

Hand these to a data-broker removal skill and track them as one node. Some sites refuse
removals for residents of states without a comprehensive privacy law; record the refusal
and move on. A "request submitted" page isn't removal: wait for the site's confirmation
email and recheck the listing.
