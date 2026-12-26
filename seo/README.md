# Pen A Story daily SEO engine

Runs every day with no laptop. A scheduled Claude task does the research and writing, commits here, and the
`SEO publish` GitHub Action (`.github/workflows/seo.yml`, script `seo/publish.py`) puts it live.

**Main goal: app downloads.** Runs 3x daily (IST): 9:41 new app-install post + 2 internal-link edits · 14:41 conversion sweep (10 link/CTA edits a day, 3 title/meta fixes) + app store listing drafts (aso.md) · 18:41 verify what went live, Quora drafts, indexing/ranking check. LinkedIn paused (Surya, 26 Dec 2026). WordPress login is in GitHub secrets and works (26 Dec). Work log in worklog.md. Use Play links with referrer=utm_source%3D<channel>... so downloads show by source in Play Console.

Surya's decision (4 Dec 2026): Pen A Story only (not Vydic). Claude may publish new posts and fix titles/meta on
penastory.com directly, without asking. He gets one short daily summary.

## Folders
- `posts/` one new blog post a day (front matter format in `publish.py`)
- `fixes/` title / meta-description / focus-keyword fixes on existing pages
- `linkedin/` one LinkedIn post a day (posted by the Action once the LinkedIn secrets exist)
- `quora/` Quora answer drafts. Quora has no posting API and bans bots, so these are never auto-posted.
- `keywords.md` keyword log: every keyword already targeted, so nothing repeats or cannibalises
- `published.jsonl` what went live (written by the Action)
- `../status/seo.json` anything waiting on a missing secret

## Content rules (Surya's)
- All titles except The Indian Cyclist and The Unforgotten Heroes are app-only eBooks: blog posts send readers to the
  app, never to a website checkout. Paperback pages: /the-indian-cyclist-landing-page/ and /the-unforgotten-heroes-sp/
- App links: Android https://play.google.com/store/apps/details?id=com.penastory.app.pen_a_story ·
  iOS https://apps.apple.com/in/app/pen-a-story/id6747184071
- Never say a book is free (the app is free; books may be paid). No fake stats, quotes, reviews or testimonials.
- No AI filler ("unlock", "embark", "dive into", "discover the magic", "in today's fast-paced world").
- Never change slugs/URLs of existing pages, never delete anything, never touch themes, plugins or settings.

## Secrets needed (one-time, repo Settings -> Secrets and variables -> Actions)
- `WP_USER`, `WP_APP_PASSWORD` (WordPress -> Users -> Profile -> Application Passwords)
- `LINKEDIN_TOKEN`, `LINKEDIN_AUTHOR` (optional; LinkedIn developer app, token lasts ~60 days)
