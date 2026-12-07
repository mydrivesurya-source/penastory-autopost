# App Store Optimization drafts (Pen A Story)

Store listings can't be changed from this repo. Each dated block is a ready-to-paste draft for Play Console
(Main store listing) and App Store Connect. Newer blocks don't repeat older ones.
Limits: Play title 30, short description 80, full description 4,000. App Store name 30, subtitle 30,
keywords 100 (comma-separated, no spaces; words already in the name/subtitle don't need repeating), promotional text 170.

---

## 2026-12-05 (afternoon run): first audit + full rewrite

### What the listings say today (checked 5 Dec 2026, 14:50 IST)
- **Play:** title "Pen a Story" (lower-case "a", and no keyword in the title). Full description is about 60 words,
  has typos ("Our platform give readers", "a e-Publishing house"), opens with "Dive into books" and names no book,
  author, genre or language. Last updated 7 Oct 2025. 500+ downloads. Category Books & Reference.
- **App Store:** name "Pen A Story", subtitle "Where readers feel the ink" (poetic but carries no search word).
  The description is release notes for v1.0.3 ("Add to Cart, Read Purchased Books... secure payments"),
  which tells a stranger nothing about what they can read.
- **Competitors** (Pratilipi, Kindle, Storytel, Wattpad, Google Play Books): every one leads with *where/when* you read
  ("On your way to office, on your break, in your bed"), a concrete catalogue claim, languages, and bullet features.
  Pratilipi and Storytel both name Indian languages in the first lines. Pen A Story's listing does none of this,
  and its real edge (curated, edited books by named Indian authors, Ramayana for children, kids' story books)
  is invisible.

### Google Play: ready to paste
**App name (30):** `Pen A Story - eBooks & Stories`

**Short description (72/80):**
`Read Indian authors: kids' stories, Ramayana, romance & self-help eBooks`

**Full description:**
```
Pen A Story is an Indian e-publishing house, and this is our reading app. Every book here is written by an
Indian author and edited by our team, so you get finished, proof-read books, not unedited drafts.

Read on the metro, in a school pick-up queue, or ten minutes before bed. Open a book, read a preview,
and buy only the books you want to keep.

WHAT YOU CAN READ
• Children's stories and bedtime stories, including 2Min Stories (Surya Teja): stories short enough for one bedtime
• RAMAYANA by Vamsi Krishna Dasari: an illustrated retelling of Rama's journey for young readers, in 13 short chapters
• Romance: Four Hearts One Story (Vishal Varshney) and The Secret to Love That Lasts (Sukanya Biswas)
• More from our authors: The Rise of Sun's Grove (Surya Teja), Camera on His Shoulder (Jasveer Singh Dangi),
  The Unseen Curriculum (Vibhuti Vaid) and The Indian Cyclist

HOW IT WORKS
• The app is free to download
• Read a preview of any book before you buy
• Books you buy stay in your library on your account
• Browse by genre: children's, mythology, romance, self-help, parenting, thriller and more

FOR AUTHORS
Pen A Story also publishes new Indian writers. Visit penastory.com/publish to send us your manuscript.

Questions or a book you'd like to see? Write to us through penastory.com/contact-us.
```
(Surya: before pasting, confirm the genre list matches what's live in the app, and add a line on offline reading or
languages only if the app supports them. I left those out because I couldn't verify them.)

### App Store: ready to paste
- **Subtitle (27/30):** `Indian eBooks for every age`
  (keep "Where readers feel the ink" as the first line of the description instead; it's a good brand line, just not a search term)
- **Keywords (96/100):** `ebook,stories,kids,ramayana,mythology,bedtime,indian,authors,romance,novel,reading,english,short`
- **Promotional text (170):** `New this month: RAMAYANA by Vamsi Krishna Dasari, an illustrated retelling for young readers in 13 short chapters. Preview it free in the app.`
- **Description:** use the Play full description above, with "Where readers feel the ink." added as its first line.
  Move the v1.0.3 release notes to the "What's New" field, where they belong.

### Screenshot messaging (both stores)
Neither the Play nor the App Store page I fetched showed listing screenshots with captions. Competitors use
5-8 screenshots with one short caption each. Suggested set of 5, one idea per frame:
1. "Books by Indian authors, edited and ready to read" (home shelf)
2. "Bedtime stories that fit in 2 minutes" (2Min Stories cover + reader view)
3. "RAMAYANA for young readers: 13 short chapters" (Ramayana cover + an illustrated page)
4. "Read a preview before you buy" (preview screen)
5. "Your library goes where you go" (library screen)

### Why these words
Play has no keyword field; Google indexes the title, short description and full description. "eBooks", "stories",
"kids", "Ramayana", "bedtime" and "Indian authors" match the searches the blog already targets
(story reading app for kids India, Ramayana for kids in English, short story app India), so the site and the store
listing pull for the same terms.

---

## 2026-12-06 (afternoon run): send each blog's readers to a matching store page, refresh signals, Hindi listing

### Re-check (6 Dec 2026, 14:45 IST)
- **Play:** unchanged since yesterday. Still the ~60-word description ("Dive into books . Our platform give readers...") and
  **last updated 7 Oct 2025**, 14 months ago. Nothing from the 5 Dec draft has been pasted yet; that draft is still the first job.
- **App Store:** unchanged (subtitle "Where readers feel the ink"). In "You might also like", Apple shows Scread
  ("AI-Powered Reading Companion"), so Apple currently files us next to generic reading tools, not Indian books.
- **New competitors checked:** ACK Comics (Amar Chitra Katha) opens with "glorious stories from India... myths and legends"
  and states its catalogue size and subscription price in the first paragraph. Matrubharti leads with "a community of
  Indian language lovers" and a numbered "How to use" list. Both put the *Indian* angle in sentence one, and ACK owns
  mythology for kids, so our Ramayana listing copy should name the author and the age group to stand apart.

### 1. App Store Custom Product Page: "Ramayana for kids" (App Store Connect -> Custom Product Pages)
Apple allows separate product pages with their own screenshots and promo text and their own URL (`...?ppid=<id>`).
Make one for the Ramayana / kids traffic and use its URL on the iOS button of the Ramayana blog posts.
- **Promotional text (≤170):** `RAMAYANA by Vamsi Krishna Dasari: Rama's journey retold for young readers in short chapters. Read a preview in the app, then read together at bedtime.`
- **Screenshots, in order:** Ramayana cover -> an illustrated inside page -> chapter list -> 2Min Stories cover -> library screen.
- Do the same later for a "short stories" page (2Min Stories first) to match the /short-story-app-india/ post.

### 2. Google Play custom store listing for the same traffic (Play Console -> Grow -> Store presence -> Custom store listings)
Play lets you add custom listings and (where your account offers it) give one its own URL. If the URL option is there,
create "ramayana-kids" with:
- **Short description (75/80):** `RAMAYANA for young readers by Vamsi Krishna Dasari, plus Indian kids' stories`
- **Feature graphic text (1024x500):** `RAMAYANA for young readers  |  Read it in the Pen A Story app`
If the URL option isn't offered, skip this; the main listing rewrite from 5 Dec covers the same words.

### 3. "What's new" text for the next app update (both stores)
A listing last updated in Oct 2025 looks abandoned to readers comparing apps. Ship any small update and paste:
```
New books from Indian authors, including RAMAYANA by Vamsi Krishna Dasari for young readers.
Smoother reading and faster library loading. Thank you for reading with Pen A Story.
```
(Edit the second line to match what the update actually changes.)

### 4. Hindi translation of the Play listing (Play Console -> Store listing -> Manage translations -> Hindi hi-IN)
Our site has a ranking page for "Hindi story app" (/hindi-story-app-read-hindi-stories-online/). Only do this if Hindi
books are live in the app; otherwise the translation will mislead and drive uninstalls.
- **Title (≤30):** `Pen A Story - ई-बुक्स और कहानियाँ`
- **Short description (≤80):** `भारतीय लेखकों की किताबें: बच्चों की कहानियाँ, रामायण, रोमांस और सेल्फ-हेल्प`

### 5. Ask for ratings at the right moment (code change for the app developer, not listing text)
Both stores rank and convert on ratings, and the Play page shows very few. Use the official prompts:
Google Play In-App Review API (Android) and `SKStoreReviewController` / `requestReview` (iOS). Trigger it once,
right after a reader finishes a book or a chapter, never on first launch. No incentives for reviews (both stores ban that).

### Feature graphic for the main Play listing (1024x500)
Text: `Books by Indian authors  |  Kids' stories, Ramayana, romance  |  Read on your phone`
Show 3 real covers (2Min Stories, RAMAYANA, Four Hearts One Story) on the right; keep text on the left third so it isn't
covered by the play button on video listings.

---

## 2026-12-07 (afternoon run): what wins Play search for our keywords, a reading-not-games angle, winter-break event

### Re-check (7 Dec 2026, 14:50 IST)
- **Play:** still unchanged: title "Pen a Story", ~60-word description, **last updated 7 Oct 2025**, 500+ downloads.
  The 5 Dec rewrite is still the first job; nothing below works as well until that is pasted.
- **App Store:** unchanged.

### What I found in Play search (India, 7 Dec)
Searched Play for the terms our blog targets and read the top 5 results for each:
- **"ramayana for kids":** all 5 are games or puzzle apps (Ramayan Stories: Jigsaw Puzzle, Lipi Epics: Mahabharat Ramayan,
  Ramayana: Journey of Shri Ram, Ramayana: Clash of Ram, Ramayan: Hanuman & Vanara Sena). **Not one is a book to read.**
  Every one has "Ramayan/Ramayana" in the app title. Lipi Epics (updated 12 Nov 2026) opens with
  "Turn Screen Time Into Learning Time!"; Journey of Shri Ram (updated 8 Nov 2026) lists its 10 stages as bullets.
- **"bedtime stories":** all 5 top results have "Bedtime Stories" or "Bedtime Books" in the title.
- **"short stories":** Tricky Dramas, Short Stories for Kids to Read, Wattpad, Short Story Lovers, Inkitt; again the phrase sits in the title.
- **"indian ebooks":** Google Play Books, Libby, generic eBook readers. No Indian publisher in the top 5.

Takeaway: on Play the title and the first lines of the description carry most of the search weight, and the
"read the Ramayana with your child" slot is empty because competitors are games and videos. That is our opening.

### 1. Short description A/B test (Play Console -> Grow -> Store listing experiments)
Run once the 5 Dec listing is live. Test the short description only, 50/50, for at least 7 days, with
"first-time installers" as the metric. Keep the 5 Dec line as control:
- **Control (72/80):** `Read Indian authors: kids' stories, Ramayana, romance & self-help eBooks`
- **Variant B (77/80):** `Ramayana and bedtime stories to read with your child, by Indian authors`
- **Variant C (66/80):** `Short stories and eBooks by Indian authors. Read before bed or on the metro`
B goes after the empty "Ramayana, but a book" slot; C goes after "short stories". Keep whichever wins, then test the next.

### 2. "Reading, not another game" paragraph (both stores)
Parents comparing us with the Ramayana games and video apps need a reason to pick a book. Add this as the second paragraph
of the full description (Play) and description (App Store), right after the opening:
```
Looking for screen time that is actually reading? RAMAYANA by Vamsi Krishna Dasari tells Rama's story in short chapters
a child can read alone or with you at bedtime. No levels, no ads between pages, just the story.
```
(Surya: delete "no ads between pages" if the app shows ads anywhere. I could not check this from outside the app.)

### 3. Winter-break event (App Store In-App Events + Play Promotional content)
Schools in many states break in late December and families travel. Our 7 Dec blog post is about reading on train journeys,
so the store and the site can say the same thing in the same weeks. Run 20 Dec 2026 to 4 Jan 2027.
- **App Store Connect -> In-App Events** (event name ≤30, short description ≤50, long description ≤120):
  - Event name (26): `Winter Break Story Shelf`
  - Short description (45): `Short stories for trains, flights and car rides`
  - Long description (113): `2Min Stories, RAMAYANA and more by Indian authors, picked for long journeys. Download before you leave and read on the way.`
  - Badge: "Special Event". Event card image: three covers (2Min Stories, RAMAYANA, The Rise of Sun's Grove) on a train-window background.
- **Play Console -> Grow -> Promotional content**, type **"Event"**: same name and short text as above. Link the deep link to the 2Min Stories book page if the app supports deep links.
(Only claim "download to read offline" if the app really supports offline reading; the long description above avoids saying it.)

### 4. Play app tags (Play Console -> Store presence -> Store settings -> Manage tags)
Play lets you pick up to 5 tags that describe the app's content. Tags help Play place the app next to similar apps
(today it sits next to generic readers). Choose from Play's list the closest matches to:
books / eBooks, short stories, children's books or kids' stories, mythology, fiction. Check the tag list for exact names.

### 5. Same words on the site and the store (for the developer / Surya)
Once the queued blog posts are live they send readers to Play with `referrer=utm_source%3Dblog...`. After a week, open the
Play Console acquisition report (store listing acquisitions, tracked channels / UTM view) and compare installs from `blog`, `linkedin` and `quora`. Paste the numbers into seo/worklog.md (or tell the scheduled task)
so the keyword choices can follow what installs, not only what ranks.
