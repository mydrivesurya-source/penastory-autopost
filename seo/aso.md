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

## 2026-12-08 (afternoon run): Ramayana slot is filling up, iOS keyword clean-up, teen page, German listing, trailer

### Re-check (8 Dec 2026, 14:45 IST)
- **Play:** unchanged ("Pen a Story", ~60-word description with "Dive into books", **last updated 7 Oct 2025**, 500+ downloads).
- **App Store:** unchanged (subtitle "Where readers feel the ink", description = v1.0.3 release notes, language: English only, no ratings shown yet).
  The 5 Dec rewrite is still job one.

### What changed among competitors (searched Play India + App Store India today)
- **Play "indian mythology stories":** a new book-style app, *Stories of Hinduism — Ramayana* (picture on every page, read-aloud), went live on **6 Dec 2026**
  (1+ downloads). *Epic Mahabharata: Story app* has 10K+ installs, updated Aug 2026. *Krishna Stories Game* has 50L+ installs and was updated 30 Nov 2026.
  So the "Ramayana as a real book" slot from the 7 Dec note is no longer empty. Our edge over them is a **named author and an edited, published book**, which none of them say.
- **App Store "ramayana":** 3 of the top 8 are games; the books that rank are *Ramayan In hindi language* (1,553 ratings), *Ramayan RamCharitManas* and
  *Ramayana: Ram Katha & Manas*. Indian searchers type **"ramayan"** (no final a) as often as "ramayana"; our keyword field only has the second.
- **App Store "short stories":** the top 6 are all short-drama video apps (DramaBox, ReelShort, Kuku TV, GoodShort...). We can't win "short" on iOS; the word is wasted there.
- **App Store "pen a story":** we are #1, with 0 ratings shown. Brand search is fine; ratings are the gap (see the 6 Dec in-app review note).

### 1. App Store keyword field v2 (replaces the 5 Dec line once the 5 Dec subtitle "Indian eBooks for every age" is live)
Apple already indexes words in the name and subtitle, so "indian" and "ebook" in the keyword field were doubled up, and "short"/"english" can't rank (above).
- **Keywords (96/100):** `stories,kids,children,ramayana,ramayan,mythology,bedtime,authors,romance,novel,reading,teen,epic`
- Changes: removed `ebook, indian` (in subtitle), `short, english` (won't rank); added `ramayan` (Hindi spelling people type), `children`, `teen`, `epic`.

### 2. Trust line against the new Ramayana / Mahabharata story apps (both stores, description paragraph 3)
```
Every book here is written by a named Indian author and edited by a publishing house, not crowd-posted.
Read a preview before you buy.
```
(144 characters. Same idea, shorter, for a screenshot caption: "Real books by Indian authors, edited and published".)

### 3. Second Custom Product Page / custom store listing: "Mythology for teens" (ties to the 8 Dec blog post)
App Store Connect -> Custom Product Pages -> new page; Play Console -> Custom store listings (target via the blog's UTM link once live).
- **Page name (internal):** `Mythology for teens`
- **Promotional text (154/170):** `RAMAYANA in short chapters, plus an original fantasy, The Rise of Sun's Grove. Stories a teenager can finish on the bus. Preview any book free in the app.`
- **Screenshot order:** 1 RAMAYANA cover + "Rama's story, short chapters" · 2 The Rise of Sun's Grove cover + "An original Indian fantasy" ·
  3 reader screen + "Read on the bus, before class, before bed" · 4 preview screen + "Read a preview before you buy".
- Link this page (its `ppid` URL) from the teen post's iOS button in a later edit, so teen-post visitors land on teen screenshots.

### 4. German App Store localization for RAMAYANA (App Store Connect -> App Information -> Localizable info -> add German)
The /ramayana/ page says the book is an **English and German eBook** and has a "When Indian mythology meets Germany" section, but the App Store listing has
English only, so German iPhone users searching in German never see us. Add a German (de-DE) localization; it is indexed in the German storefront:
- **Subtitle (30/30):** `Indische Geschichten als eBook`
- **Promotional text (115/170):** `RAMAYANA von Vamsi Krishna Dasari: Ramas Reise in 13 kurzen, illustrierten Kapiteln. Lies die Leseprobe in der App.`
- **Keywords (≤100):** `ramayana,indien,mythologie,kinderbuch,geschichten,ebook,lesen,epos,kinder,märchen`
- Check first that the German edition is actually buyable inside the iOS app and that the app is available in Germany (Pricing and Availability).
  Have a German speaker check the text before pasting.

### 5. Use the Ramayana launch trailer on Play
The /ramayana/ page already has a launch video (wp-content/plugins/penastory-ramayana/assets/launch-video.mp4). Play shows a video at the top of the
listing if you add a YouTube URL: upload the trailer to the Pen A Story YouTube channel (public or unlisted, ads off), then Play Console ->
Main store listing -> Video -> paste the URL. Pair it with the 6 Dec feature graphic (the graphic becomes the video thumbnail).
On the App Store an app preview must mostly show the app itself, so record a 15-30 sec screen capture instead: open RAMAYANA, page through 2 chapters, end on the cover.

## 2026-12-09 (afternoon run): kids' search words, a "written by people" trust line, Play family settings

### Re-check (9 Dec 2026, 14:50 IST)
- **Play:** unchanged ("Pen a Story", description opens "Dive into books . Our platform give readers...", **last updated 7 Oct 2025**, 500+ downloads).
- **App Store:** unchanged (v1.0.3, subtitle "Where readers feel the ink", no ratings shown). The 5 Dec rewrite is still job one.

### What wins Play India search for kids' reading (searched today)
- **"stories for kids english":** all top 10 carry *Stories* + *Kids/Bedtime* in the app name: English Stories Kids - Offline (10L+), English Kids Stories,
  Little Stories: Bedtime Books (50L+), Bedtime Books Stories For Kids, Short Stories for Kids to Read... None is by a publisher with named Indian authors.
- **"kids ebooks" / "reading challenge kids":** Epic: Kids' Books & Reading (1Cr+, updated 16 Nov 2026) is #1 for both; short description
  "Learn with read-to-me books, ebooks, stories & videos for grade school children". A small app literally named *Reading Challenge* ranks #1 for that phrase.
- **Little Stories (50L+)** opens its description with "Our authors and illustrators don't use generative AI". Parents now look for this.
- Our listing has none of the words "kids", "children", "bedtime" or "English" anywhere, so Play has nothing to match us on for the whole kids cluster
  that all 4 queued blog posts target.

### 1. Kids paragraph for the Play full description (paste as paragraph 2 of the 5 Dec description)
Play indexes the full description, so put the exact phrases parents type in plain sentences (not a keyword list, which Play penalises):
```
For parents: bedtime stories and short English stories for kids, written by Indian authors. 2Min Stories has
stories short enough for one bedtime. RAMAYANA tells Rama's journey for children in 13 short illustrated chapters.
Good for a winter-break reading challenge, a long train journey or ten minutes before bed.
```
(314 characters. Every book named is in the app today; adds "kids", "children", "bedtime", "English", "reading challenge".)

### 2. "Written by people" trust line (both stores; Play description paragraph 1, App Store promotional text)
Only paste if it is true for every book in the app (text and illustrations). If any cover or illustration used AI tools, skip this one.
- **Play / App Store description line:** `Every book is written by a real Indian author and edited by our publishing team. No AI-written stories.`
- **App Store promotional text (117/170):** `Stories for kids, Ramayana and more, written by Indian authors and edited by a publishing house. No AI-written books.`
- **Screenshot caption (5th slot):** `Written by people. Edited by a publisher.`
Note: one block of the App Store page's data shows the phrase "AI-Powered Reading Companion" (flagged 6 Dec). If that is our own text, remove it in
the same update; it contradicts this line and files us with AI tools instead of books.

### 3. Play "Target audience and content" check (Play Console -> Policy and programs -> App content)
Our blog sends parents to the app with kids' books. If the target audience declared there includes ages under 13, Google's Families policy applies
(ads, data collection and content must be suitable for children). If it is 13+ only, Play may not show us to parents browsing the Kids area.
Ask the developer which ages are declared. Decide one of:
- **13+ only, kids' books bought by parents:** keep it, and say "for parents to read with their children" in the description (item 1 already does).
- **Include under-13s:** check the Families policy requirements first (no third-party ad SDKs that aren't Families-certified, privacy policy covers children).
Don't change this declaration without the developer: a wrong answer can get the app pulled from Play.

### 4. Short description variant D for the 7 Dec experiment (run after B vs C finishes)
- **Variant D (75/80):** `Bedtime stories for kids, Ramayana and eBooks by Indian authors, in English`
Matches the "stories for kids english" wording that the top 10 apps rank on, while keeping the publisher angle none of them have.

## 2026-12-10 (afternoon run): adult readers, the web-novel crowd, commute captions, New Year event

### Re-check (10 Dec 2026, 14:45 IST)
- **Play:** unchanged (description opens "Dive into books . Our platform give readers...", **last updated 7 Oct 2025**, 500+ downloads).
- **App Store:** unchanged (v1.0.3, subtitle "Where readers feel the ink", release notes still the launch text). The 5 Dec rewrite is still job one.

### What wins Play India search for adult reading words (searched today)
Today's blog post targets adult commuters, so I checked the words an adult types instead of the kids' words checked on 9 Dec.
- **"english novels":** #1 is *Novels & Books English Offline* (50L+), an app of public-domain classics that sells "works without internet".
  #2-10 are web-novel apps: Inkitt (50L+), AlphaNovel, Wattpad, GoodNovel (1Cr+), Allnovel, FantacyStory, MegaNovel, Novelclub, WebNovel.
- **"romance novels":** AnyStories, GoodNovel, Inkitt, Dreame, FictionMe, Wattpad, WebNovel, Buenovela, Pratilipi (5Cr+). All web-novel/serial apps.
- **"short reads":** a kids' app, then Readink (10L+), ReadShort (short dramas), GoodNovel, Tapon, Inkitt. "Short" now pulls in drama-video apps on Play too, not just iOS.
- **"books to read offline":** ReadEra, Play Books, Wattpad, Libby, Kindle, Inkitt, GoodNovel, PocketBook, Epic, Pratilipi.
- What they sell: GoodNovel "500,000+ original books... 1,000+ new chapters added daily"; Readink "100,000+ serialized stories", mafia/billionaire/werewolf
  romance. Their model is endless chapters unlocked with coins. None of them is a publisher of edited, complete books by named Indian authors.
- So for adults we can't win on volume. The gap is the reader who is tired of chapter-coin apps and wants a finished, edited book. Say that plainly.

### 1. Adult paragraph for the Play full description (paste as paragraph 3, after the 9 Dec kids paragraph)
Plain sentences with the words adults type ("novels", "romance", "thriller", "self-help", "English", "commute"):
```
For grown-up readers: English novels and short books by Indian authors, edited by a publishing house. A mystery
like Perfume by Bhadrinath Pulagam, Secret Folder by Siva S Paluri, the friendship-and-love story Four Hearts,
One Story by Vishal Varshney, and short self-help reads like Minimalist Living and Limitless. Each book is
complete, so you can start on the metro and finish it in a week of rides.
```
(All five titles are in the app today, per their product pages and today's post. No "offline" claim: only add "read without internet" once the developer confirms it works.)

### 2. "Complete books, not endless chapters" line (Play description line 2 + App Store promotional text)
Only paste if it is true that a reader buys a whole book once inside the app (not chapter by chapter with coins). Product pages show one price per book, so it looks true; confirm with the developer.
- **Description line:** `Complete books, not endless chapters. Buy a book once and read it to the last page.`
- **App Store promotional text (120/170):** `Complete novels and short books by Indian authors. No endless chapters, no coins per chapter. Read on your commute.`
- **Short description variant E for the Store listing experiment (76/80):** `Complete books by Indian authors. No endless chapters, no coins per chapter.`
  Run E against the control once the kids variant D test ends; it speaks to the adult reader leaving GoodNovel/Readink-type apps.

### 3. Commute screenshot set for an App Store Custom Product Page "Read on the metro" (and Play custom store listing)
Point today's blog post and LinkedIn link at this page (custom product page URL with `?ppid=`; Play custom listing works with the referrer link). Captions, in order:
1. `Read on the metro` (cover grid: Perfume, Secret Folder, Four Hearts One Story)
2. `One chapter a stop. Finish a whole book this month.` (51 chars; reading screen)
3. `Mystery, romance, drama, self-help by Indian authors` (genre browse screen)
4. `Pick up where you left off` (only if the app keeps your page; confirm first)
5. `Free app. Buy only the books you want.` (store/book page with price visible; keeps the never-call-books-free rule)

### 4. New Year reading event (App Store In-App Event + Play Promotional content), 1-31 Jan 2027
Follows the 20 Dec-4 Jan winter-break kids event (7 Dec draft), so the store page has an adult event ready as soon as that ends.
- **Event name (29/30):** `New Year: 1 book a month club`
- **Short description (49/50):** `One book a month by an Indian author, on your ride`
- **Long description:** `Make 2027 the year you read again. Pick one book a month from Indian authors, read a chapter on your commute, and finish it by month-end. Start with Perfume, Four Hearts, One Story or Minimalist Living.`
- **Badge:** Challenge. Submit by 20 Dec (Apple review takes a few days; events can be published up to 14 days early).
- Blog tie-in: the 10 Dec commute post already has a 4-week habit plan; link to the event from it in January.

## 2026-12-11 (afternoon run): "reading habit" is an open Play keyword, data-safety check, habit paragraph

### Re-check (11 Dec 2026, 14:45 IST)
- **Play:** unchanged (last updated 7 Oct 2025, 500+ downloads, rated 3+, in-app purchases, category shown under Family).
- **App Store:** unchanged (v1.0.3, category Books, 4+). The 5 Dec rewrite is still job one.

### What wins Play India search for habit words (searched today, tied to today's "one book a month" blog post)
- **"reading habit":** Readaily: Book & Reading Log (1K+), Habit Tracker, MindUP.AI: Build Reading Habit (1K+), Loop Habit Tracker,
  Habits, Habit Book, everyday, Readbit: Book Tracker & Habits (100+), Bookmory (10L+), Habit Radar.
  Several of the top 10 have only 100+ to 1K+ installs, so this is a term a 500+ app can realistically rank for, as long as the words
  "reading habit" are in the title or short description. None of these apps has any books in it; they are logs. We are the only one
  where the reader actually gets a book to read.
- **"reading challenge":** owned by kids' learn-to-read apps (Readability, Duolingo ABC, Endless Reader). Not our searcher; skip.
- **"book reading app india":** ReadEra, Play Books, Kindle, Pratilipi, Wattpad, MyFavReads, PocketBook. Head term, too strong for now.

### 1. Short description variant F for the Store listing experiment (76/80)
`Build a reading habit with complete eBooks by Indian authors. Kids & adults.`
Run it after variants D (kids) and E (adults). It is the only variant that targets a low-competition Play search term.

### 2. "Reading habit" paragraph for the Play full description (paste as the last paragraph before the book list)
Uses the exact words people search, and only claims what the app does (sells and shows books):
```
Want to build a reading habit? Pick one book a month. Read one chapter on the metro, in the lunch break or before
bed, and finish it by the end of the month. Start with a short one: 2Min Stories by Surya Teja for children, or
Four Hearts, One Story by Vishal Varshney for grown-ups. Our blog has a free 12-month plan for 2027.
```
(The "free" here refers to the blog plan, not the books. Link: penastory.com/one-book-a-month-reading-challenge/ once it is live.)

### 3. App Store keyword field v3 (swap 2 words in the 11 Dec v2 line)
- **Keywords (99/100):** `stories,kids,children,ramayana,ramayan,mythology,bedtime,authors,romance,novel,habit,teen,epic,goal`
- Change: `reading` out (Apple matches it from "Read..." in the subtitle/promotional copy and it is a head term we can't win), `habit` and `goal` in,
  so "reading habit" and "reading goal" searches can match name + keyword combinations.

### 4. Data safety: check the declaration before New Year traffic arrives
Play shows "This app may collect: Personal info, Financial info and 5 others". For a reading app, seven data types look heavy next to
book-log rivals that declare one or two, and parents (the kids' searches from 9 Dec) read this section.
Ask the developer which of the seven the app really collects. If any are declared "just in case" (e.g. location, app activity,
device IDs not used), remove them in Play Console > App content > Data safety. Do not remove anything the app or its payment SDK
does collect; a wrong declaration gets the app pulled.

### 5. Play "Website" field
The Play "Website" link is `https://penastory.com` (home page). Set it to `https://penastory.com/app-download/` instead, so anyone tapping it from the store lands on
the page that explains app-only eBooks vs the two paperbacks, not the shop.

---

## 2026-12-12 (afternoon run): whole books vs summary apps, an open "freedom fighters" slot, Republic Day event

### Re-check (12 Dec 2026, 14:50 IST)
- **Play:** unchanged (last updated 7 Oct 2025).
- **App Store:** unchanged (v1.0.3, subtitle "Where readers feel the ink", no ratings shown). The 5 Dec rewrite is still job one.

### What wins Play India search (searched today, tied to today's gift post and the self-help / Unforgotten Heroes fixes)
- **"self help books" / "motivational books":** Bookey, Headway, Blinkist, BookSnap ("15min a book"), Mindnova and offline
  quote/story collections. Every big one sells *summaries*. Nobody in the top 10 sells the whole book by a named author.
- **"freedom fighters stories":** a weak results page: a photo-frame editor (Freedom Fighters Photo Editor, 5K+), a small
  "Freedom Fighters" app (1K+), then general story apps (Pratilipi, Pocket FM, kids' short stories). No book about Netaji, Gandhi
  and Nehru appears. A 500+ app with the right words in its listing can realistically show here, and demand peaks before
  Republic Day (26 Jan).
- **"biography books":** generic "famous people biography" reference apps; again no publisher with an actual book.

### 1. Self-help paragraph for the Play full description (paste after the adult paragraph from 10 Dec)
Answers the summary apps head-on without naming them, and only claims what the app does:
```
Prefer the whole book to a 15-minute summary? Read complete self-help eBooks by Indian writers:
Minimalist Living (declutter your home and your schedule), Love Life and Work (career and family without burning out)
and Limitless (for when you feel stuck). Read a preview first, buy only what you want, keep it in your library.
```

### 2. Freedom-fighters paragraph for the Play full description (and the App Store description)
```
THE UNFORGOTTEN HEROES: Netaji Subhas Chandra Bose, Mahatma Gandhi and Jawaharlal Nehru in short, simple biographies
for students from Class 6, parents and teachers. Courage, truth and vision, told chapter by chapter.
Read the eBook in the app, or order the paperback from penastory.com.
```
Check first: the website's product page /product/the-unforgotten-heroes/ describes the book as *fiction about ordinary,
forgotten people*, while the landing page /the-unforgotten-heroes-sp/ says it is biographies of the three leaders. Use the
paragraph above only once the in-app description matches the landing page (see worklog, 12 Dec).

### 3. Short description variant G for the Store listing experiment (77/80)
`Complete eBooks by Indian authors: self-help, freedom fighters, kids' stories`
Run after D, E and F. It adds the two searches checked today without dropping "Indian authors".

### 4. Republic Day In-App Event / Promotional Content (both stores)
- **Name (App Store ≤30):** `Republic Day: Read the Heroes` (29)
- **Short description (≤50):** `Netaji, Gandhi and Nehru, in a book for students` (48)
- **Long description:**
  `Read The Unforgotten Heroes before 26 January: short biographies of Netaji Subhas Chandra Bose, Mahatma Gandhi and
  Jawaharlal Nehru, written in simple language for students and families. Read a chapter a day with your child.`
- **Dates:** 15-26 Jan 2027. Badge: Special Event (App Store). On Play, use Promotional Content (LiveOps) with the same text.
  Submit the App Store event by 5 Jan (review takes days; events can be shown up to 14 days ahead).
- Only run it if the paid/free status of the eBook in the app is stated correctly; never call the book free.

### 5. Gift-season promotional text (App Store, ≤170, swap in until 31 Dec)
`Giving a book this Christmas? Paperbacks of The Indian Cyclist and The Unforgotten Heroes ship across India; every other title reads in the app.` (144)
Matches today's blog post /gift-ideas-for-book-lovers-india/ so gift searchers who tap the iOS button see the same message.

## 2026-12-13 (afternoon run): Play files kids' apps by age/grade, we are "books to read together", not a phonics app

### Re-check (13 Dec 2026, 14:50 IST)
- **Play:** unchanged (last updated 7 Oct 2025, 500+ downloads).
- **App Store:** unchanged (v1.0.3, subtitle "Where readers feel the ink"; release notes still list "Add to Cart"). The 5 Dec rewrite is still job one.

### What wins Play India search for parent words (searched today, tied to today's fixes on the reading-habit and books-by-age posts)
- **"kids reading app india":** learn-to-read apps own it: Read Along by Google, Learn to Read - Duolingo ABC, Khan Academy Kids,
  Superfonik, plus Epic. These teach phonics; none sells books by Indian authors. We should not try to look like a phonics app.
- **"story books for kids by age":** Little Stories, Bedtime Books Stories For Kids, English Stories Kids - Offline, Epic, Kidly.
  Several put a grade or age in the app name ("Grade 1 Reading For Kids", "3rd Grade Reading App For Kids").
- **"read aloud books for kids":** Vooks, Novel Effect, ReadingBuddy, Readmio: all built around a parent (or the app) reading aloud.
- Takeaway: parents search by **age** and by **reading together**. Our listing mentions neither, while our blog posts already sort every kids title by age.

### 1. Age-ladder paragraph for the Play full description (paste after the 9 Dec kids paragraph)
Ages are the ones on our own website pages; recheck each against the in-app book page before pasting.
```
Books by age, for parents to read with their children:
Ages 3-8: 2Min Stories (one story per bedtime). Ages 4-10: Hello, Am Nisha. Ages 5-10: Where Are My Boots?
Ages 4-12: The Jungle Grace. Ages 6-14: Journey of Chandrayaan-3. Read together at any age: RAMAYANA.
Class 6 and up: The Unforgotten Heroes. Teens: The Rise of Sun's Grove.
```
(~390 characters. Adds "by age", "ages", "read with their children" without a keyword list.)

### 2. "Read together" line for the App Store promotional text (≤170) and Play description line 1
`Short books to read aloud with your child, sorted by age 3 to teen, by Indian authors. Preview a chapter before you buy.` (119)
Use only if every book has a preview in the app (the 5 Dec rewrite assumes it does). Do not say "free books".

### 3. Screenshot set + Custom Product Page "Books by age" (App Store Connect -> Custom Product Pages; Play: custom store listing)
For the blog posts /best-childrens-books-india-by-age-2026/ and /reading-habit-children-india-guide-2026/, whose iOS buttons can point to this page's URL.
1. `Books for every age, 3 to teen` (library filtered to kids' titles)
2. `Ages 3-8: a story per bedtime` (2Min Stories reader screen)
3. `Read it aloud together` (Where Are My Boots? or The Jungle Grace page, illustration visible)
4. `Ages 6-14: India's Moon mission` (Journey of Chandrayaan-3)
5. `Class 6+: Netaji, Gandhi, Nehru` (The Unforgotten Heroes; swap in from 15 Jan for Republic Day)
Promotional text for the page: the line in item 2.

### 4. Short description variant H for the Store listing experiment (78/80)
`Kids' books by age and eBooks by Indian authors. Read aloud with your child.`
Run after variant G. It tests the age + read-aloud wording against D's "bedtime stories" wording.

### 5. iOS "What's new": replace the launch notes on the next build
Live notes still read "Add to Cart, Read Purchased Books". The next build's notes should describe reading, not a cart, e.g.
`Books now sorted by age for young readers. Faster reader and smoother page turns. Bug fixes.` Use only the parts that are true for that build.

## 2026-12-14 (afternoon run): "Hanuman" is an open book slot on Play, iOS keyword swap, a Ram Navami to Hanuman Jayanti event

### Re-check (14 Dec 2026, 14:55 IST)
- **Play:** unchanged (title "Pen a Story", description still says "It is a e-Publishing house", last updated 7 Oct 2025, 500+ downloads).
- **App Store:** unchanged (subtitle "Where readers feel the ink"; description is still the v1.0.3 release notes with "Add to Cart"). The 5 Dec rewrite is still job one.

### What wins Play India search for Hanuman / Ramayana words (searched today, tied to today's post /hanuman-stories-for-kids/)
- **"hanuman stories for kids":** top 10 = Hanuman Stories Game, Hanuman Stories & Wallpaper, Hanuman Chalisa for Kids, Ramayan: Hanuman & Vanara Sena,
  Hanuman Adventure: Ramayan Game, Hanuman Ansh (Chalisa / Bajrangbali Run), Sunderkand/Jaap, Shri Hanuman Chalisa & Katha.
  Games, wallpapers and chant apps. **Not one is a book written to be read.**
- **"ramayana book english":** Ramayan Katha Hindi & English, Valmiki Ramayan Hindi English, Ramayana Book One (english), several Valmiki apps,
  Ramayanam by Chaganti Garu. Searchers want an English Ramayana; every result is a scripture/translation app, none a modern retelling by a named author.
- **"mythology ebooks":** Mythology Book, Mythology Books Offline, Hindu Mythology Books, Egyptian Mythology Books, then general readers (Kobo, Gutenberg).
- Others seen: Lipi Epics: Mahabharat Ramayan (1L+, "anime videos, audio stories & brain games"), Vedify (10+, gamified lessons), Datu (1K+, bedtime stories).
- Takeaway: on Play, "Hanuman" and "Ramayana in English" searchers only find games and chant apps. A plain sentence naming Hanuman and an English retelling
  in our description can put us in those results without a keyword list.

### 1. Hanuman paragraph for the Play full description (paste right after the Ramayana line of the 5 Dec rewrite)
Chapter names are the ones on /ramayana/; recheck against the in-app book before pasting.
```
Hanuman stories for children, in English: RAMAYANA by Vamsi Krishna Dasari retells Rama's journey in 13 short,
illustrated chapters, including "Hanuman, the Great Friend" and "Journey to Lanka". A modern English retelling to read
with your child or on their own, not a chant or a game.
```
(~300 characters. Adds "Hanuman stories", "for children", "in English", "retelling" once each.)

### 2. App Store keyword field v4 (97/100; use from 1 Jan, when the New Year "goal" word stops earning)
- **Keywords:** `stories,kids,children,ramayana,ramayan,mythology,bedtime,authors,romance,novel,habit,teen,hanuman`
- Change from the 11 Dec v3 line: removed `epic` (the brand word of Epic: Kids' Books, which we can't outrank) and `goal` (seasonal); added `hanuman`.

### 3. Ram Navami to Hanuman Jayanti In-App Event (App Store) / Promotional Content (Play)
Ram Navami 2027 is Thursday 15 April and Hanuman Jayanti (Chaitra Purnima, North India) is Tuesday 20 April (dates: hindutone.com festival pages).
Telugu, Tamil and Kannada calendars mark Hanuman Jayanti on other dates, so the text says "Hanuman Jayanti week" without a regional date.
- **Event name (≤30):** `Ramayana Week: Rama to Hanuman` (30)
- **Short description (≤50):** `Read Rama's story with your child, 15-20 April` (46)
- **Long description:** `From Ram Navami to Hanuman Jayanti, read one chapter of RAMAYANA a day with your child: Rama's exile, Sita, and Hanuman's leap to Lanka, retold in simple English with illustrations.`
- **Badge:** Special Event. **Dates:** 15-20 Apr 2027; submit by 1 April (events can show up to 14 days before start). Never call the book free.

### 4. Short description variant I for the Store listing experiment (78/80)
`Ramayana and Hanuman stories in English, plus kids' books by Indian authors.`
Run in March, ahead of the event above. Tests mythology-first wording against variant H's age + read-aloud wording.

### 5. If the Hanuman Chalisa (line-by-line meaning) book is in the app, name it
The website has a /hanuman-chalisa/ landing page for a "Hanuman Chalisa - line by line meaning and moral wisdom" book, but the store listings never
mention it, and on Play the Hanuman Chalisa results are all chant/audio apps, not a book that explains the verses. If the eBook is in the app, add one line
to the Play description: `Hanuman Chalisa with the meaning of every verse in simple English, for children and families.` If it is paperback-only, leave it out.

## 2026-12-15 (afternoon run): "Ramayana characters" is a games-and-quiz slot on Play, a five-heroes line, a Telugu Play listing

### Re-check (15 Dec 2026, 14:50 IST)
- **Play:** unchanged (title "Pen a Story", description still ends "It is a e-Publishing house", updated 7 Oct 2025, 500+ downloads, Books & Reference).
- **App Store:** unchanged (v1.0.3, released 8 Oct 2025; description is still the launch release notes). The 5 Dec rewrite is still job one.

### What wins store search for character / kids-Ramayana words (searched today, tied to today's post /ramayana-characters-for-kids/)
- **Play India "ramayana characters":** Ramayan Archery (game), Ramayana: Clash of Ram (game), RamaVaani: Ramayana Story, Ramayana Quiz,
  Shri Ramayana Shlokamaala, Ramayanam by Chaganti Garu, Lipi Epics (1L+), Ramayan: 3D Adventure, Ramayan Story Character Status (10+ downloads),
  Ramayana University. Games, a quiz, shlokas and a WhatsApp-status app: **no book that introduces the characters**.
- **Play India "ramayana for kids":** jigsaw puzzles, a 3D action game, a colouring book, hidden-object games, Ramcharitmanas (Hindi), Lipi Epics.
- **Play India "mythology stories for kids":** God Mythology Stories Offline, Krishna Stories Game, FoxStoria, Gita and Mahabharata For Kids, Bhakti Katha.
- **App Store India "ramayana kids":** Arya, Pratham Pranam, Chimes, FamzoLearn, Maitri Kids, AwwwKids, Quizzin, Katha Room, Bedtime Hindu Stories.
  All kids audio/story apps with 0-88 ratings each. A thin field; we are not in it because our name, subtitle and description never say "kids" + "Ramayana" together.
- **Play India "read books online":** Google Play Books, ReadEra, Kindle, Libby, Wattpad, Audible, GoodNovel, WeRead, Moon+, Inkitt, Kobo.
  Global giants; not a store keyword worth chasing (we target it on the website instead, see today's /online-books-india-app/ fix).

### 1. "Five heroes" line for the Play full description (paste after the 14 Dec Hanuman paragraph)
Names and values are the ones on /ramayana/ ("Five heroes. Five lessons for life."); recheck against the in-app book before pasting.
```
Meet the Ramayana's heroes: Rama (courage), Sita (dignity), Lakshmana (devotion), Bharata (humility) and Hanuman
(friendship), with Ravana, Jatayu and the vanaras of Kishkindha. Each chapter ends with a short moral to talk about together.
```
(~250 characters. Puts the character names people search for ("Sita", "Lakshmana", "Bharata", "Ravana") in the description once each,
which games and quiz apps own today.)

### 2. Screenshot caption for the values page (add as slot 3 of the 5 Dec Ramayana Custom Product Page set)
`Five heroes, five lessons: Rama to Hanuman` (41 characters). Use a screenshot of the in-app page that shows the five heroes and their values.
Every other "ramayana kids" result shows a game or audio player; a reading page with a moral is the difference a parent sees.

### 3. Telugu translation of the Play listing (Play Console -> Store listing -> Manage translations -> Telugu te-IN)
RAMAYANA was launched at Telugu Sambaralu 2026 and is by a Telugu author; Telugu-language phones see the English listing today.
The books are in English, so the Telugu text says so. Have a Telugu reader check the wording before saving.
- **Title (24/30):** `Pen A Story: పిల్లల కథలు`
- **Short description (69/80):** `ఇంగ్లీష్‌లో రామాయణం, పిల్లల కథలు, భారతీయ రచయితల పుస్తకాలు ఒకే యాప్‌లో`
  (= "Ramayana in English, children's stories, books by Indian authors, in one app.")
- **Full description:** translate the first paragraph of the 5 Dec rewrite only, and add one line in English at the end:
  `Books in this app are in English.` Never call the books free.

### 4. iOS subtitle test for the kids-Ramayana field (only after the 5 Dec subtitle has run 4 weeks)
- **Subtitle B (27/30):** `Ramayana & stories for kids`
Apple indexes the subtitle more heavily than the description; the App Store "ramayana kids" results above have 0-88 ratings each,
so this is a field where a word change can move us. Compare App Store Connect -> App Analytics -> Sources -> App Store Search impressions
before and after; keep whichever subtitle brings more product page views.

---

## 2026-12-16 (afternoon run): people comparing reading apps, "pay per book, keep it" line, Promoted In-App Purchases on iOS

### Re-check (16 Dec 2026, 14:50 IST)
- **Play:** unchanged (title "Pen a Story", description starts "Discover, Read stories Like Never Before / Dive into books", updated 7 Oct 2025, no rating shown).
- **App Store:** unchanged (v1.0.3, released 8 Oct 2025, 0 ratings; description is still the launch release notes, which list "Book Previews, Add to Cart, Read Purchased Books"). The 5 Dec rewrite is still job one.

### What the apps people compare us with say (read today, tied to today's fixes on /kindle-vs-penastory-best-ebook-app-indian-readers/ and /penastory-vs-pratilipi-best-ebook-app-india-2026/)
- **Kindle (Play, 4.7 from ~49L ratings, updated 30 Nov 2026):** opens "READ ANYTIME, ANYWHERE / On the bus, on your break, in your bed", then "over seven million Kindle eBooks" and "try any eBook before you buy, with a free sample", then Kindle Unlimited (a subscription).
- **Pratilipi (Play, 4.8 from ~9.9L ratings, updated 4 Dec 2026):** "India's largest digital platform connecting readers and writers in 12 Indian languages", "25 Lakh+ stories ... from 250,000 writers"; its second paragraph reuses Kindle's "on your break, in your bed" line almost word for word. Model: serial stories + Premium subscription.
- **Play India search "pratilipi":** Pratilipi Comics, Pratilipi FM, Play Books, Wattpad, Kindle, WebNovel, Storytel, Pocket FM, GoodNovel, Inkitt. **"kindle alternative":** Kindle, Kobo, ReadEra, Prestigio, Moon+, Gutenberg readers. **"ebook app india":** Play Books, Kindle, generic EPUB/PDF readers, Kobo.
  Nobody in these results says "pay once per book, no subscription" or "edited by a publishing house". Both giants win on size; we can't. We can win on "finished, edited books, priced per book, yours to keep".
- **Rule for us:** don't put "Kindle", "Pratilipi" or "better than ..." in either listing. Google's store-listing guidance says "don't compare your app or game to other apps or games" and "Don't include misleading or irrelevant references to other apps or products" ([Play Console Help](https://support.google.com/googleplay/android-developer/answer/13393723?hl=en)). Catch comparison searchers on the website (the two pages fixed today) and send them to the store with the tracked links.

### 1. "Pay per book, keep it" line for the Play full description (paste as line 2, before the 10 Dec "Complete books" line)
Our own site pages say books are bought one at a time in the app from ₹49 ("buy once, own forever"). Confirm with the app team that no book is sold by subscription or by chapter before pasting.
```
No subscription. Pick a book, read a preview, pay once for that book (from ₹49) and it stays in your library.
```
(~110 characters. Says "the app is free, books are priced" honestly, and answers the first question someone leaving a subscription app has.)

### 2. Short description variant J for the Store listing experiment (75/80)
`Edited books by Indian authors. No subscription: pay per book and keep it.`
Run after the earlier variants finish. Test against the current winner, not alongside it.

### 3. App Store Promoted In-App Purchases: put RAMAYANA in App Store search (App Store Connect -> In-App Purchases -> Promotional image, then Promote)
Apple lets an app show up to 20 in-app purchases on its product page; they "can display in search results" and may be featured
(only non-consumable/subscription purchases appear in search; consumables don't) ([Apple](https://developer.apple.com/app-store/promoting-in-app-purchases/)).
If each book is sold as its own non-consumable IAP, this lets a search for "Ramayana" show the book itself, not just the app.
- **Developer step first:** the app must implement `paymentQueue(_:shouldAddStorePayment:for:)` in its `SKPaymentTransactionObserver` (or the StoreKit 2 equivalent), so a tap on the store opens the app and continues the purchase.
- **Image:** 1024 x 1024 PNG/JPG, not a screenshot: the RAMAYANA cover on a plain background.
- **Display name (30 max):** `RAMAYANA: Illustrated, English` (30)
- **Description (45 max):** `Rama's story for young readers, 13 chapters` (43)
- Next to promote, same pattern: `2Min Stories` (12) / `Short stories you can finish in two minutes` (43), then `The Unseen Curriculum` (21) with a 45-character line taken from its book page.
If books are consumables or are bought through a web cart instead of IAP, skip this item (it won't work).

### 4. App Store promotional text for "switchers" (≤170; swap in from 1 Jan when the gift-season text comes down)
`Finished, edited books by Indian authors. No subscription and no coins per chapter: preview, buy the book once, keep it in your library.` (136)
Promotional text can be changed without a new build, so this can go live the same day.

## 2026-12-17 (afternoon run): "moral stories" is how parents search, a romance paragraph that matches the store, iOS keyword v5

### Re-check (17 Dec 2026, 14:50 IST)
- **Play:** unchanged (title "Pen a Story", og:description "It is a e-Publishing house", updated 7 Oct 2025).
- **App Store:** unchanged (v1.0.3, launch release notes as description, no ratings shown). The 5 Dec rewrite is still job one.

### What wins store search for kids' value-story words (searched today, tied to today's post /kindness-stories-for-kids/)
- The kids' story apps that surface for "moral stories for kids" put the phrase in the **app name** itself, e.g. "Hindi Kahaniya Gyan Ki- Moral Stories For Kids" ([App Store](https://apps.apple.com/in/app/hindi-kahaniya-gyan-ki-moral-stories-for-kids/id1206360841)); Story Duuniyaa ([App Store](https://apps.apple.com/in/app/story-duuniyaa/id1632069104)) also shows up. These are story-collection/audio apps, not a publisher of named-author books.
- Neither Pen A Story listing contains "moral", "values" or "kindness" anywhere, although our store pages say RAMAYANA's 13 chapters "each end with a simple moral" and Hello Am Nisha is about a girl who "spreads kindness". That is the gap.

### 1. "Stories with a moral" paragraph for the Play full description (paste after the 15 Dec "Five heroes" line)
```
Stories with a moral, by real authors. RAMAYANA tells Rama's story in 13 short illustrated chapters, each ending with a simple moral to talk about together. Hello Am Nisha follows a little girl who spreads kindness wherever she goes. 2 Minute Stories has short tales for ages 3-8 that fit into bedtime.
```
(All three claims are taken from the book pages on penastory.com, checked today. Play indexes the full description, so "moral" and "kindness" start counting the day this goes live.)

### 2. App Store keyword field v5 (97/100; replaces v4 from 14 Dec, use from February)
`stories,kids,children,ramayana,ramayan,mythology,bedtime,authors,romance,novel,moral,teen,hanuman`
Swap: `habit` out (the New Year habit window ends in January; it lives on in the description), `moral` in. Apple combines keywords across the name, subtitle and keyword field, so don't repeat words already in the app name or subtitle; check App Store Connect search impressions 4 weeks after the swap.

### 3. Correction for the romance line of the 5 Dec rewrite (Play description, "Romance:" bullet)
The website store's Romance category lists **Four Hearts, One Story** and **Secret Folder** (checked today). The 5 Dec draft named The Secret to Love That Lasts there; it is not in that category. Paste this instead:
```
• Romance: Four Hearts, One Story (friendship, silent love and sacrifice) and Secret Folder (a young politician and a fearless journalist on opposite sides of the same truth)
```
Descriptions taken from each book's store page. This matches today's site fix on /indian-romance-story-app/, so a reader who clicks from Google sees the same two books on the store page.

### 4. Screenshot caption for the kids set (slot 2 of the 13 Dec "Books by age" set, or the 5 Dec main set)
`Every RAMAYANA chapter ends with a moral to talk about` (51)
Image: the last page of a RAMAYANA chapter showing its moral line, with the cover small in the corner. A parent searching "moral stories" sees the reason in the first two screenshots, without opening the description.

## 2026-12-18 (afternoon run): mystery readers are sold coins and weekly passes, a suspense paragraph, a students paragraph, version gap

### Re-check (18 Dec 2026, 14:55 IST)
- **Play:** title "Pen a Story", short description "It is a e-Publishing house", updated 7 Oct 2025, 500+ downloads, no rating shown. "What's new" now reads "Pen A Story - Version 1.0.5".
- **App Store:** v1.0.3 (8 Oct 2025), subtitle "Where readers feel the ink", not enough ratings to show; description area is still the launch release note. The 5 Dec rewrite is still job one.

### What mystery/thriller apps sell (read today, tied to today's fix on /best-thriller-ebook-app-india/)
- **BookTok: Mystery Crime Novels** ([App Store](https://apps.apple.com/us/app/-/id6748603748)): pitches daily new chapters; in-app purchases are coin packs plus a Weekly VIP ($6.99) and Annual VIP ($69.99).
- **Scream: Suspense & Romance** ([App Store](https://apps.apple.com/us/app/-/id1555324728)): "daily-released chapters", coin packs from $0.99 to $24.99, coins also earned through daily logins.
- Both sell the *chapter* and the *habit loop*. Neither listing names an author. Pen A Story sells whole books by named Indian authors, and neither of our listings uses the words "mystery", "suspense" or "thriller" except in one genre list (5 Dec draft). That is the opening for a reader tired of coin-locked chapters.

### 1. "Mystery and suspense" paragraph for the Play full description (paste after the 17 Dec "Stories with a moral" paragraph)
```
Mystery and suspense, start to finish. Perfume by Bhadrinath Pulagam is a story of mystery, love and sacrifice, where a secret perfume holds a dark past. Secret Folder by Siva S Paluri puts a young politician and a fearless journalist on opposite sides of the same truth. Winternight is a mystery for young readers, set on the darkest night of the year. Whole books, no chapters locked behind coins.
```
(Book lines taken from each book's page on penastory.com today. "No chapters locked behind coins" is safe only if the app sells each book as one purchase; Surya to confirm before pasting. It names no competitor, in line with Play's metadata policy.)

### 2. "For students" paragraph for the Play full description
```
For students and young professionals: short self-help books you can finish in a week of commutes. Limitless on confidence and habits, Love Life and Work on balancing study, work and relationships, Minimalist Living on clearing your space and your schedule.
```
(Descriptions condensed from the three store pages. Matches today's fix on /best-ebook-app-for-students-india/, so a student who clicks through from Google lands on a store page naming the same three books.)

### 3. Screenshot caption for the adult set (replaces slot 3 of the 10 Dec commute set when a suspense screenshot is ready)
`Whole mystery novels by Indian authors` (38)
Image: Perfume and Secret Folder covers side by side, with the first page of Perfume open beneath. Says "whole book" and "Indian author" in one look, the two things coin-chapter apps can't.

### 4. Release notes for the next iOS build (fixes the version gap)
Play is on 1.0.5; iOS is still on 1.0.3 with the launch note doing the work of a description. When 1.0.5 ships on iOS, use the "What's New" text to say what a reader gets, not that the app launched:
```
New books to read: Perfume, Secret Folder and Winternight for mystery fans, RAMAYANA in 13 illustrated chapters for families, and self-help titles like Limitless. Faster reading and bug fixes.
```
(Only include "Faster reading and bug fixes" if the build actually has them. Book list matches the website store today.) A fresh version also refreshes the "Updated" date on the listing, which shoppers read as a sign the app is alive.

## 2026-12-19 (afternoon run): "digital library" searchers meet free government apps, no-ads is now provable, Education as second category, World Book Day event

### Re-check (19 Dec 2026, 14:50 IST)
- **Play:** unchanged (title "Pen a Story", short description "It is a e-Publishing house", updated 7 Oct 2025, 500+ downloads, rated 3+, Books & Reference / Family, "What's new" Version 1.0.5). New detail read today: the listing shows **no "Contains ads" label**, and Data safety says **"Committed to follow the Play Families policy"** and "No data shared with third parties".
- **App Store:** unchanged (v1.0.3, subtitle "Where readers feel the ink", category Books, 4+, in-app purchases). Description is still the launch note and still says "Add to Cart". The 5 Dec rewrite is still job one.

### What the "digital library" apps say (read today, tied to today's fix on /digital-library-india/)
- **Rashtriya e-Pustakalaya** (National Book Trust; [App Store](https://apps.apple.com/in/app/rashtriya-e-pustakalaya/id6475687147)): free, no in-app purchases, category **Education**, 4+, 3.9 from 93 ratings. Pitches non-academic books for children and adolescents in 23 languages.
- **National Digital Library India** (IIT Kharagpur; [App Store](https://apps.apple.com/us/app/id6749219272)): subtitle "One Library All of India", category **Education**, free; pitches exam preparation and research.
- **BitRead Books** ([Play](https://play.google.com/store/apps/details?id=com.bitreadapp)): short description "Read Free Ebooks & Audiobooks, translate 130+ languages & AI book summaries", 10K+ downloads, **Contains ads**.
- Takeaway: a parent searching "digital library" or "kids e-library" finds free government apps first. We can't beat "free", and must not say books are free. What we can say that they don't: new books by named, living Indian authors, edited and illustrated, with no ads. Both government apps sit in Education; we sit only in Books.

### 1. "No ads, made for families" line for the Play full description (paste as the last line of the 9 Dec kids paragraph)
```
No ads anywhere in the app, so a child reading on your phone sees the story and nothing else.
```
(Safe now: Play shows no "Contains ads" label and the listing says it follows the Play Families policy. This also settles the 7 Dec note asking Surya to check for ads; "no ads between pages" in that draft can stay. Remove this line if ads are ever added.)

### 2. "Not a free archive, a publisher" paragraph for the Play full description and the App Store description (after the age-ladder paragraph)
```
Pen A Story is a publishing house, not an archive. Every book in the app is a finished, edited book by a named Indian author: RAMAYANA retold in 13 illustrated chapters, 2Min Stories for a quick bedtime read, Camera on His Shoulder, Four Hearts One Story and more. Read a preview, buy the book you want, and it stays on your account.
```
(Speaks to the reader who arrives from "digital library" or "e-library" searches and has already seen the free government apps. Names no other app, per Play's metadata policy. Book names checked against the website store and blog rules today.)

### 3. App Store secondary category: Education (App Store Connect -> App Information -> Category -> Secondary)
Keep **Books** as primary. Add **Education** as secondary. Both government library apps that parents and teachers find for "digital library" / "e-library" are filed in Education, and our kids' titles (RAMAYANA with a moral per chapter, Hello Am Nisha, Journey of Chandrayaan-3, the word-search and drawing books) fit there honestly. A secondary category costs nothing and adds us to Education browse lists. No review needed beyond the next submission. (Don't switch the primary: Books is where adult readers browse.)

### 4. World Book Day In-App Event (App Store) / Promotional Content (Play), 16-23 April 2027
- **Event name (≤30):** `World Book Day: Indian Authors` (30)
- **Short description (≤50):** `A week of books by Indian writers, for every age` (49)
- **Long description (≤120):** `For World Book Day on 23 April, we put our Indian authors up front: RAMAYANA for families, 2Min Stories, and new reads.` (118)
- **Badge:** Special Event. **Image:** three covers (RAMAYANA, 2Min Stories, Four Hearts One Story) on the brand red.
- Why: the 23 April lists ("8 apps every reader in India should know", [Free Press Journal, 2026](https://www.freepressjournal.in/tech/world-book-day-2026-8-book-apps-every-reader-in-india-should-know-about)) named Goodreads, Kindle, Storytel, StoryGraph, Pratilipi, Bookly, Play Books and Matrubharti, and no Indian publisher's own app. Running the event (and pitching that writer with the event link in early April) gives the press something new to name. Run it after the Republic Day (12 Dec) and Ram Navami to Hanuman Jayanti (14 Dec) events; check the dates don't overlap.

## 2026-12-20 (afternoon run): kids' comic apps sell heroes by name, an adventure paragraph, variant K, an adventure screenshot

### Re-check (20 Dec 2026, 14:50 IST)
- **Play:** unchanged (title "Pen a Story", short description "It is a e-Publishing house", updated 7 Oct 2025, 500+ downloads, Version 1.0.5).
- **App Store:** unchanged (v1.0.3, subtitle "Where readers feel the ink"). The 5 Dec rewrite is still job one.

### What India's kids' story apps say (read today, tied to today's post /courage-stories-for-kids/ and today's fix on /best-indian-childrens-adventure-books-2026/)
- **ACK Comics** (Amar Chitra Katha; [App Store](https://apps.apple.com/in/app/ack-comics/id633372668)): Books, 9+, 4.1 from 342 ratings. First lines sell *who is inside*: "India's myths and legends, kings and queens, thinkers and philosophers, explorers and adventurers". Second paragraph states the model plainly: buy single titles or subscribe.
- **Tinkle Comics** (same publisher; [App Store](https://apps.apple.com/in/app/tinkle-comics/id1451712144)): Books, 4+, 4.1 from 244 ratings. Opens by naming characters (Suppandi, Shambu, Tantri the Mantri, WingStar). Both apps waste "What's new" on "Bug fixes and performance improvements".
- Takeaway: the two biggest Indian kids' story brands lead with named heroes and kinds of adventure, not with the app. Our listing names no adventure title and never uses the words adventure, brave or mystery for children. Parents searching "adventure stories for kids" / "brave stories" in the stores meet comics; a prose adventure line is an open slot.

### 1. "Adventure and courage" paragraph for the Play full description and App Store description (paste after the 18 Dec "Mystery and suspense" paragraph)
```
For readers aged 8 and up who want an adventure: The Rise of Sun's Grove (action and comedy by Surya Teja), A Journey of Chandrayaan 3 (India's moon mission as a story), The Jungle Grace (wildlife and the forest) and Winternight (a mystery that keeps you guessing). And for courage, RAMAYANA: Jatayu, Hanuman and Sita, retold in short chapters.
```
(All five titles are on the penastory.com eBook store today; Surya: confirm each is live in the app before pasting, and drop any that isn't. Words "adventure", "courage", "mystery", "moon mission", "jungle" are not in the listing yet.)

### 2. Short description variant K for the Store listing experiment (73/80)
```
Brave heroes, space, jungle & mystery: adventure eBooks by Indian authors
```
Run after J. Tests an adventure-first promise (what ACK/Tinkle lead with) against the age/bedtime and mythology wordings of D, H and I. Keep the winner on Play only if store listing visitors to installs improves.

### 3. Screenshot caption for an adventure screenshot (kids set, slot 4; image: the Chandrayaan 3 and Jungle Grace covers side by side, or an inside page)
- Headline (≤30): `Adventures for ages 8+` (22)
- Sub-line: `By Indian authors. Moon missions, jungles, mysteries.` (52)
(Uses the same layout as the 13 Dec "Books by age" set. No ratings, numbers or quotes on the image.)

### 4. Play "What's new" for the next Android release (≤500; Play shows it under the version)
```
New in the app: adventure eBooks for ages 8+, including A Journey of Chandrayaan 3 and The Jungle Grace. RAMAYANA now has a moral at the end of each chapter to talk about together. Faster reading and bug fixes.
```
(ACK and Tinkle use this space for "bug fixes" only; it's free promotional space on the listing. Edit the first two sentences to whatever the release actually adds; keep only true statements. Check the "moral at the end of each chapter" line against the RAMAYANA eBook before use.)

## 2026-12-21 (afternoon run): reader apps sell comfort settings, we sell books; a "no e-reader needed" paragraph, variant L, a feature checklist

### Re-check (21 Dec 2026)
- **Not re-checked today.** This run couldn't open our own Play and App Store pages (page access wasn't approved). Last confirmed state is 20 Dec: Play title "Pen a Story", short description "It is a e-Publishing house"; App Store v1.0.3. If the 5 Dec rewrite hasn't been pasted yet, it is still job one.

### What the "read on your phone" apps say (read today, tied to today's post /how-to-read-books-on-your-phone/)
- **Classic eReader** ([Play](https://play.google.com/store/apps/details?id=com.bart.ereader)): 10K+ downloads, 4.0. Sells "comfortable reading on phones and tablets", then page curl, night mode, font size, brightness.
- **Kitab** ([Play](https://play.google.com/store/apps/details?id=com.kitab.reader); stored copy, Oct 2026): 100+ downloads. Short description lists "highlights, bookmarks, search, fonts and themes"; body names light, sepia and dark themes and offline reading.
- **OpenLeaf** ([Play](https://play.google.com/store/apps/details?id=cc.openleaf.app)): 1K+ downloads, 4.5. Leads with "Zero ads, no subscriptions".
- **Kobo Books** ([App Store India](https://apps.apple.com/in/app/kobo-books-audiobooks/id301259483); stored copy, Oct 2026): subtitle "Your eBook library, anywhere"; names custom fonts, Night Mode and sync.
- Takeaway: the three small Play apps are empty readers; you bring your own files. They win on settings. We bring the books. Our copy should say that first, then name only the comfort settings our app really has.

### 1. "No e-reader needed" paragraph for the Play full description and App Store description (paste after the 10 Dec adult paragraph)
```
No e-reader needed, and no files to hunt for. The books are already in the app: open Pen A Story on your phone, choose a book by an Indian author and start reading. Four Hearts One Story or Perfume for you, 2Min Stories for the kids at bedtime.
```

### 2. Reading-comfort line: paste only the parts that are true
Surya or the developer: open any book in the app and tick what exists, then delete the rest from the line.
- [ ] change text size  - [ ] dark or night mode  - [ ] brightness inside the reader  - [ ] opens a downloaded book in flight mode  - [ ] reopens at the last page read
```
Make it comfortable: change the text size, switch to dark mode, read offline once a book is downloaded, and pick up at the page where you stopped.
```
(Several website pages already promise offline reading. If the flight-mode test fails, those pages need correcting too. Any box left unticked is a sensible next feature: every app above names font control.)

### 3. Short description variant L for the Store listing experiment (73/80)
```
Read on your phone: whole books by Indian authors, for grown-ups and kids
```
Run after K. Tests the "phone, no Kindle" reader against the age, mythology and adventure wordings.

### 4. App Store promotional text for January (127/170; an alternative to the 16 Dec "switchers" text)
```
Your phone is already your e-reader. Pick a story by an Indian author, start with ten pages tonight and see where it takes you.
```

### 5. Screenshot caption for the adult set (21/30)
`Read 10 pages tonight`
Image: one hand holding a phone, page 1 of Four Hearts One Story open. Reuses the ten-page idea from the reading-habit posts, so the store and the site say the same thing.

## 2026-12-22 (afternoon run): both stores now let one listing win a chosen search word; keyword-matched pages for the four drafts we already have

### Re-check (22 Dec 2026)
- **Not re-checked today.** Our own Play and App Store pages (and the Blinkist/Headway Play pages) could not be opened in this run: the page-fetch permission timed out. Last confirmed state is still 20 Dec (Play title "Pen a Story", short description "It is a e-Publishing house"; App Store v1.0.3). If the 5 Dec rewrite isn't pasted yet, it is still job one; everything below sits on top of it.

### What changed in the stores (read today)
- **App Store:** custom product pages can now be given keywords. Apple: "This lets your custom product page appear in search results for those selected keywords, rather than your default product page", and "each keyword combination is unique to a single product page". Up to 70 custom pages; their metadata goes through review, which can be done without an app update ([Apple](https://developer.apple.com/app-store/custom-product-pages)). Phiture (Aug 2025) says keywords are picked from Apple's suggestions, which come from the keyword field of that localization, and that manual entry isn't supported ([Phiture](https://phiture.com/blog/keyword-based-custom-product-pages-cpps-arrive-in-app-store-connect/)). So a word must be in our keyword field before a custom page can claim it.
- **Google Play:** a custom store listing can target "Users who discover your app on Play using specific search terms" (audience: Search keywords; pick from keywords that already bring traffic, or search new ones). Up to 50 listings. A listing can also have its own URL: `https://play.google.com/store/apps/details?id=com.penastory.app.pen_a_story&listing=<name>` ([Play Console Help](https://support.google.com/googleplay/android-developer/answer/9867158?hl=en)). Listings aren't auto-translated.
- Why it matters for us: until now every searcher, whether they typed "ramayana" or "kids stories", saw the same generic first screenshot. We already drafted four themed pages (6, 8, 10, 13 Dec) that were only reachable from blog links. Matching them to search words puts the right first screenshot in front of searchers too.

### 1. Keyword map for the four custom pages (App Store Connect -> Custom Product Pages -> page -> Keywords; Play -> Custom store listings -> Target audience -> Search keywords)
Each word goes to one page only (Apple requires unique combinations). Words not listed stay with the default page.
| Custom page (drafted) | App Store keywords (must be in the keyword field v2/v5) | Play search keywords (pick if Play suggests them) |
|---|---|---|
| Ramayana for kids (6 Dec) | `ramayana`, `ramayan`, `hanuman` | ramayana for kids, ramayan story, hanuman stories |
| Mythology for teens (8 Dec) | `mythology`, `epic`, `teen` | indian mythology books, mythology stories |
| Books by age (13 Dec) | `kids`, `children`, `bedtime`, `moral` | kids stories, bedtime stories, moral stories |
| Read on the metro (10 Dec) | `novel`, `romance`, `reading` | novels to read, romance stories, reading app |
Order of work: build the Ramayana page first (it has the strongest book behind it and the clearest search word), check its impressions in App Store Connect after 4 weeks, then add the others. If Play doesn't list a keyword as one that brings traffic, leave that row for Play until it does.

### 2. Play listing URLs for the blog buttons (needs the developer, not listing text)
Give each Play custom listing a URL name, then add it to the tracked link (referrer stays, so Play Console still shows the source):
- `&listing=ramayana-kids` on /ramayana/, /ramayana-for-kids-in-english/, the Hanuman and Ramayana-characters posts
- `&listing=books-by-age` on the kids' story posts (courage, honesty, friendship, kindness, bedtime)
- `&listing=read-on-the-metro` on /reading-on-your-daily-commute/, /how-to-read-books-on-your-phone/
Example: `https://play.google.com/store/apps/details?id=com.penastory.app.pen_a_story&listing=ramayana-kids&referrer=utm_source%3Dblog%26utm_medium%3Dorganic%26utm_campaign%3Dramayana-for-kids-in-english`
Only switch a post's link after the listing is live; a `listing=` name that doesn't exist falls back to the main page.

### 3. Fifth custom page: "Own your books" for people comparing with subscriptions (ties to today's fix on /kindle-unlimited-india-review-2026/)
- **App Store keywords:** add `library` to the keyword field when the next swap happens, then assign `library` + `authors` to this page.
- **Promotional text (137/170):** `Read a preview, buy the book once, keep it in your library. Finished, edited books by Indian authors, read on the phone you already have.`
- **Screenshots, in order:** library screen with several bought books -> a book page showing the preview button -> reading screen -> cover grid.
- **Play custom listing** (`&listing=own-your-books`), short description (61/80): `Buy a book once and keep it. Edited eBooks by Indian authors.` Link it from the Kindle Unlimited and Kindle-vs pages.
Confirm with the app team that bought books really stay in the library after reinstalling before using "keep it".

## 2026-12-23 (afternoon run): price-searchers on Play meet second-hand paperback shops; a "read tonight, no delivery" line and a sixth custom page for working readers

### Re-check (23 Dec 2026, store pages read directly)
- **Play:** unchanged. Title "Pen a Story", short description "It is a e-Publishing house", long description opens "Dive into books ." (the word "Dive" is the AI-filler kind we avoid), 500+ downloads, no rating shown, updated 7 Oct 2025, Books & Reference, "What's new" Version 1.0.5.
- **App Store:** unchanged. v1.0.3 (08/10/2025), Books, 4+, 75.4 MB, "not enough ratings", launch release notes still listing "Add to Cart".
- None of the drafts from 5-22 Dec has been pasted yet. If only one thing gets done this week: replace the Play short description (5 Dec draft). It is 80 characters and needs no developer.

### What price-searchers see on Play (read today)
- Searches like "cheap books app India" / "books under 100 app" return used and second-hand paperback marketplaces, not eBook apps: **BookChor** ("Buy | Sell | Donate | Request | Search - Old, Used, Second hand Books in India", 4.2, 10L+ downloads), **Book Bharat** ("Books at lowest prices! Fast delivery, COD & wide selection.", Shopping category), NearBook, BookLal.
- Their promise is a low price plus delivery and cash on delivery. None of them can say "read it tonight". That is the gap: a reader who wants a cheap book today waits days for a parcel.
- Self-help searches ("self help books app India") return offline public-domain readers and summary apps (Self Improvement Books offline, Book Summaries: Self-Help). The whole-books-vs-summaries line was drafted on 12 Dec; not repeated here.

### 1. Long-description paragraph for price-conscious readers (paste after the opening paragraph; 236 chars)
```
No parcel, no delivery wait, no cash on delivery. Pick a book in the app, read the preview, buy only that book and start reading in a minute. Good for the book you want tonight, on a train, or the night before a long weekend.
```
Paste only after confirming in the app that a bought book opens straight away (no email link, no download from the website).

### 2. Play short-description variant M for the listing experiment (61/80)
```
Read tonight, no delivery wait. eBooks by Indian authors.
```
Run after L. Tests the "instant, no parcel" reader against the age, mythology and phone-reader wordings. Never add "free books": the app is free, books are priced.

### 3. Sixth custom product page: "Books for working people" (fits the 22 and 23 Dec posts on minimalism and work-life balance)
- **Books to feature (all confirmed 'App eBook' on the site, 22-23 Dec):** Love Life and Work, Minimalist Living, Limitless.
- **App Store keywords for this page** (add to the keyword field at the next swap, then assign): `self help`, `productivity`, `minimalism`. Leave `mythology`, `kids`, `ramayana`, `romance` with the pages mapped on 22 Dec.
- **Promotional text (126/170):**
```
Short, practical books for busy weeks: work-life balance, a calmer home, a clearer head. Read a chapter on the commute tonight.
```
- **Screenshots, in order:** Love Life and Work cover in the reader -> a reading screen mid-chapter -> library with the three books -> cover grid.
- **Play custom listing:** URL name `&listing=working-readers`; target search keywords "self help books", "productivity books" if Play lists them as traffic-bringing. Link it from /best-books-on-work-life-balance/ and /best-books-on-minimalism-india/ once both posts and the listing are live.

### 4. Screenshot caption for the default set (24/30)
`No parcel. Read tonight.`
Image: phone showing a book's page with the buy button, next to a crossed-out delivery-box icon. Pairs with paragraph 1.

## 2026-12-24 (afternoon run): "self confidence books" on Play is offline public-domain readers and summary apps; a confidence paragraph, variant N, Play search words for the working-readers page

### Re-check (24 Dec 2026, store pages read directly)
- **Play:** unchanged. 500+ downloads, no rating shown, updated 7 Oct 2025, short description still "It is a e-Publishing house".
- **App Store:** unchanged, v1.0.3.
- None of the 5-23 Dec drafts is live. Job one is still the 80-character Play short description (5 Dec draft); it needs no developer.

### What confidence searchers see on Play (searched today, tied to today's post /best-books-on-self-confidence/)
- **"self confidence books"** (Play, India): Self Improvement Books offline (4.3, 1L+; its own description says "All books in this app are public domain books"), Bookey (4.7, 1L+; "30 min key insights" summaries), then single-topic guide apps (Self Confidence Improve Guide, Self-Esteem and Confidence, Total Confidence & Self Esteem). No publisher, no current book, nothing written for Indian readers.
- **"personality development books"**: Personality Development App, Bookey, Blinkist, Headway, "Think and Grow Rich Book" (a single public-domain title). Same pattern: old texts or summaries.
- **"indian authors books"**: India Authors Academy (a course for people who want to write, 5K+), Inkitt, Wattpad, GoodNovel, Pratilipi (web fiction), NBTIndia e-Book (3.1, 1K+), Rashtriya e-Pustakalaya. No app sells finished, edited books by Indian writers in that list; it is an open slot for our "Indian authors" wording (already in variants and the keyword field v5 as `authors`).
- The summaries-vs-whole-books line was drafted on 12 Dec and is not repeated. Today's angle is the reader's problem (self-doubt), not the format.

### 1. Confidence paragraph for the Play full description and App Store description (paste after the 18 Dec "For students and young professionals" paragraph; 274 chars)
```
Stuck on self-doubt? Limitless is a self-help eBook about fear, confidence and the daily habits that move you forward. Read the preview in the app, buy it if it speaks to you, and read a chapter a night. Pair it with Love Life and Work when the pressure comes from your job.
```
Both books are listed on penastory.com as "App eBook" (Limitless confirmed again today). Don't add an author name or page count until the app team confirms them.

### 2. Play short-description variant N for the listing experiment (75/80)
```
Books for self-doubt and confidence. Preview first, buy only what you read.
```
Run after M. It tests a problem-first wording against the age, mythology, phone-reader and "read tonight" variants. Not for the default listing: the default must stay broad (kids + mythology + adult).

### 3. Play search keywords for the sixth custom page "Books for working people" (23 Dec draft)
Add, if Play Console lists them as traffic-bringing: **self confidence books**, **personality development books**, **self improvement books**. The Play results above show these words have no book publisher in them. Leave `self help` / `productivity` / `minimalism` as drafted for the App Store side. Link the page (`&listing=working-readers`) from /best-books-on-self-confidence/ once the post and the listing are live.

### 4. Screenshot caption for the working-readers set (28/30)
`Self-doubt? Start a book tonight.` is 33 and too long; use:
```
Self-doubt? Read it tonight.
```
Image: the Limitless cover open on the reading screen, a chapter heading visible.

## 2026-12-25 (afternoon run): New Year searchers on both stores meet trackers, resolution apps and single-title copies; a resolution-shelf paragraph, variant O, an App Store product page test

### Re-check (25 Dec 2026, store pages read directly)
- **Play:** unchanged. 500+ downloads, no rating shown, updated 7 Oct 2025, short description still "It is a e-Publishing house".
- **App Store:** unchanged, v1.0.3, title "Pen A Story App".
- None of the 5-24 Dec drafts is live. Job one is still the 80-character Play short description (5 Dec draft).

### What New Year searchers see (searched today, tied to today's post /books-to-start-the-new-year/)
- **Play "new year resolution books":** New Year Resolutions: Yearvana, then Google Play Books, ReadEra, PW Books, Epic, Kindle, BookSnap (15-min summaries), Kobo, Bookshelf, eBoox. Readers and a summary app; no publisher offering books matched to a resolution.
- **Play "reading goal tracker":** all ten are trackers (Goodreads, Bookmory, Bookly, Leero, OnePage, Yuuna, Bookadoro...). They log books; none sells them. People setting a January reading goal still need the book.
- **Play "habit books":** mostly single-title apps named after one book (several "Atomic Habits Offline" apps, "The Power of Habit in Hindi"), plus habit trackers.
- **App Store "new year resolution books" / "habit books" (India):** Reset365, bucket-list and goal apps, Deepstash, LeapAhead, 12min summaries, Margins and other trackers. No book publisher.
- Already drafted and not repeated: the 10 Dec New Year event, `habit`/`goal` keyword swaps (11 Dec, 14 Dec, 17 Dec), 21 Dec January promotional text, summaries-vs-whole-books (12 Dec).

### 1. "Resolution shelf" paragraph for the Play full description and App Store description (paste after the 24 Dec confidence paragraph during January only; 312 chars)
```
Set a 2027 reading goal? Here are the books to meet it. Limitless for habits and confidence, Minimalist Living for a lighter home and diary, Love Life and Work for a saner work year, and Four Hearts, One Story if the goal is simply to read more. Preview first, buy only the one you will finish.
```
All four are listed on penastory.com as App eBooks (checked 22-25 Dec). Swap it out in February. No author names for Limitless / Minimalist Living until the app team confirms them.

### 2. Play short-description variant O for the listing experiment (76/80; January only)
```
A book for each 2027 resolution. Read a preview, buy only what you'll finish.
```
Run in January, ahead of M and N if the experiment slot is free on 1 Jan. Never add "free books".

### 3. App Store product page optimization test (new: we have only drafted Play experiments so far)
Apple lets one test run at a time with up to three treatments of icon, screenshots and app previews, for up to 90 days; new treatment metadata needs App Review, and icon tests need the alternate icons inside the app binary ([Apple](https://developer.apple.com/app-store/product-page-optimization/)). So test screenshots only (no new build needed):
- **Original:** current screenshots.
- **Treatment A, "goal" first frame:** caption `Your 2027 goal starts here.` (27/30) over the library showing Limitless, Minimalist Living, Love Life and Work.
- **Treatment B, "kids" first frame:** caption `Stories your child finishes.` (28/30) over the Ramayana reading screen (ties to the kids/mythology cluster, our biggest blog cluster).
- Traffic: 50% to the treatments (25% each). Run 1 Jan to mid-Feb; whichever beats the original on conversion becomes the default set. Don't apply a winner mid-test (applying ends the test).

### 4. Screenshot caption for the Play default set, January (25/30)
```
One resolution, one book.
```
Image: the 4 app eBooks above as a 2x2 grid with a one-word label each (Habits, Declutter, Balance, Read more).

## 2026-12-26 (afternoon run): "thank you" stories on Play are bedtime and AI-story apps, a Sankranti/Pongal slot nobody holds, and Apple's featuring nomination (not drafted before)

### Re-check (26 Dec 2026, store pages read directly)
- **Play:** unchanged. 500+ downloads, no rating shown, updated 7 Oct 2025.
- **App Store:** unchanged, v1.0.3, name "Pen A Story", subtitle still "Where readers feel the ink".
- **New observation:** Apple's "You might also like" row on our page is now Telugu and devotional reading apps (Ramayanam Telugu, Grandhalayam / TeluguOne Novels, Bhagavad Gita Telugu, Yatharth Geeta) plus kids' bedtime apps (Kidtale, Story Time). Apple already files us next to Ramayana and Telugu readers, which is where the Sankranti item below aims.
- None of the 5-25 Dec drafts is live. Job one is still the 80-character Play short description (5 Dec draft).

### What "thank you" searchers see on Play (searched today, tied to today's post /gratitude-stories-for-kids/)
- **"gratitude stories for kids":** Storybook (calm bedtime), Little Stories: Bedtime Books, Short Stories for Kids to Read, Oscar Stories (AI-made stories), Your Little Hero, English Audio Stories, Bedtime Bible Stories, then two gratitude journals (Calluna, My Gratitude Jar).
- **"thank you stories kids":** Little Stories, Story Whisper, Pinkfong, several "Bedtime Stories for Kids" apps, Oscar.
- **"sankranti stories":** nothing for readers: story-template editors, status/quote makers, short-drama apps, one "Moral Stories Offline". No publisher, no festival reading. Open slot.
- The "written by people" line (9 Dec) already answers the AI-story apps; not repeated. The "Stories with a moral" paragraph (17 Dec) covers values in general; today adds only the gratitude words.

### 1. Gratitude sentence for the Play full description (append to the 17 Dec "Stories with a moral" paragraph; 176 chars)
```
Want stories about saying thank you? Read a chapter of RAMAYANA, where help is always repaid, or a 2Min Stories tale at bedtime, then ask your child who they would thank today.
```
Adds "thank you" and "bedtime" next to "moral". Only books already in the app are named. Keep "gratitude" out of the App Store keyword field (journal apps own it; we would lose).

### 2. Sankranti / Pongal reading event (Play Promotional content + App Store In-App Event), 10-17 Jan 2027
Check the 2027 festival dates before scheduling; the window covers Bhogi, Sankranti/Pongal and Kanuma/Mattu Pongal.
- **Event name (≤30):** `Sankranti Stories Week` (22)
- **Short description (≤50):** `A thank-you story a night, from Ramayana and more` (49)
- **Long description (≤120, App Store):** `For Sankranti and Pongal: one short story a night about saying thank you. Ramayana chapters and 2Min Stories, by Indian authors.` is 129, too long; use:
```
For Sankranti and Pongal: a short thank-you story each night. Ramayana chapters and 2Min Stories by Indian authors.
```
(114/120). Event type on iOS: "Special Event". Deep link: the RAMAYANA book screen. Image: kite or kolam motif with the Ramayana cover, no festival text burnt into the image (Apple rejects small text).
- On Play, link the event to the tracked listing (`&referrer=utm_source%3Dplay_event%26utm_medium%3Dorganic%26utm_campaign%3Dsankranti-2027`) if the developer can add a referrer; otherwise plain listing.
- Not repeated: New Year (10 Dec), Republic Day (12 Dec), Ram Navami-Hanuman Jayanti (14 Dec), World Book Day (19 Dec) events.

### 3. App Store featuring nomination (App Store Connect -> Featuring -> Nominations -> new). Not drafted before.
Apple asks for "a minimum of two weeks notice" and suggests nominating "up to three months in advance" ([Apple, Getting featured](https://developer.apple.com/app-store/getting-featured/)). Types are New Content, App Enhancements and App Launch; an In-App Event can be attached; up to 5 supporting URLs ([Apple help](https://developer.apple.com/help/app-store-connect/manage-featuring-nominations/nominate-your-app-for-featuring/)). Sankranti (event from 10 Jan) is 15 days away, right at Apple's minimum: nominate it by 27 Dec if someone can, otherwise just run the event. The better target is the **Republic Day** event (12 Dec draft "Republic Day: Read the Heroes", 15-26 Jan) by **1 Jan**.
- **Name:** `Republic Day: Read the Heroes` (same as the In-App Event, attach it)
- **Type:** New Content
- **Publish date:** 15-26 Jan 2027 · **Region:** India · **Platform:** iPhone, iPad
- **Description (paste):**
```
Pen A Story is an Indian publishing house; every book in the app is an edited book by a named Indian author. For Republic Day week we are highlighting stories of India's freedom fighters and RAMAYANA for children, retold in 13 short illustrated chapters. Readers preview each book before buying, and there are no ads between pages. The event runs 15-26 January for readers in India.
```
- **Helpful details:** English UI; books aimed at ages 6-14 and families; small independent publisher.
- **Supporting URLs:** https://penastory.com/the-unforgotten-heroes-sp/ , https://penastory.com/ramayana/ (both 200 today).
- Same check as 12 Dec: nominate only once the in-app description of The Unforgotten Heroes matches the landing page (biographies of Netaji, Gandhi, Nehru). If it can't be fixed by 1 Jan, nominate RAMAYANA alone as New Content for Ram Navami instead (event drafted 14 Dec), at least two weeks before it starts.
- Don't claim a rating, download count or awards. Apple may ask for promotional art if considered; have the 1024x500 feature graphic (5 Dec) and Ramayana screenshots ready.

### 4. Screenshot caption for the kids set (29/30)
```
Stories that teach thank you.
```
Image: the Ramayana reading screen on the chapter where Hanuman finds Sita, or a 2Min Stories page. Use in January, next to the Sankranti event.

## 2026-12-27 (afternoon run): Play now shows 1K+ installs; "patience stories for kids" on Play is generic bedtime, Aesop, Bible and AI-story apps with no Indian publisher

### Re-check (27 Dec 2026, store pages read directly)
- **Play:** install band moved to **1K+** (it was 500+ on 23 Dec). Everything else unchanged: short description "It is a e-Publishing house", full description still opens "Discover, Read stories Like Never Before / Dive into books", last updated 7 Oct 2025, no rating shown. The 5 Dec rewrite is still job one, and with more people reaching the page it matters more now.
- **App Store:** unchanged (v1.0.3, no ratings shown).

### What patience and moral-story searchers see on Play (searched "patience stories for kids", India, today; tied to today's post /patience-stories-for-kids/)
Top results: Little Stories: Bedtime Books, Short Stories for Kids to Read, Tap to Sleep, Bedtime Stories - Kids Books, Kids Books & Stories, English Stories Kids - Offline, Aesop's Fables, Story Time AI, Tamil Kids Stories, Bedtime Bible Stories, Oscar Stories (AI), FoxStoria. None is an Indian publisher, none names its authors, and none offers Panchatantra or Ramayana stories as a book you keep. That is the opening: "Indian stories by named authors" is the line nobody on this results page can say.

### 1. Patience sentence for the Play full description (add to the 17 Dec "Stories with a moral" paragraph; 138 chars)
```
Short stories for the waits in a child's day, at the clinic, the bus stop or the dosa queue: 2 Minute Stories and more, by Indian authors.
```
Don't promise a "patience" collection in the app unless one exists; this sentence only says the books are short.

### 2. Play short-description variant P for the listing experiment (73/80; kids' traffic)
```
Short Indian stories for kids by named authors. Read and keep every book.
```
Test against the current default and variant N/O for 14 days (Play Console -> Grow -> Store listing experiments). "Keep every book" is true only if purchases stay in the reader's library; check that with the developer before running it.

### 3. Screenshot caption for the kids set (30/30)
```
A 2-minute story for any wait.
```
Image: a 2 Minute Stories page in the reader. Pair it with the 26 Dec "Stories that teach thank you." caption, not in place of it.

## 2026-12-28 (afternoon run): festival-name searches (Pongal, Lohri) on both stores return photo frames, stickers and wish makers; Indian kids' story searches return Hindi audio and Panchatantra apps with no named authors

### Re-check (28 Dec 2026)
- Store pages could not be read directly this run (play.google.com fetch not permitted); listing state carried over from 27 Dec (Play 1K+, short description "It is a e-Publishing house", App Store v1.0.3). The 5 Dec rewrite is still job one.

### What festival and Indian-story searchers see (web search of play.google.com / apps.apple.com today, tied to today's post /makar-sankranti-stories-for-kids/)
- **"Pongal / Lohri festival stories for kids":** Pongal Photo Frame (two apps), Happy Pongal Animated Stickers, Wisher (wishes/status maker), UtsavMitra (festival planner), a Pongal games/wishes app, Lohri Greetings Messages Frame (App Store). Only one story app shows (Naani: Hindi Bedtime Stories). Nobody offers festival stories to read.
- **"Indian festival stories for children, Panchatantra, Ramayana":** Naani (Hindi bedtime audio), Hindi Stories - Kahani Kathayen, Tamil Stories With Audio, Panchtantra Ki Kahaniyan, Panchatantra Stories, Hindi Kahaniya, Vatsa: Bedtime Stories. All are anonymous story collections or audio; none is a publisher with named Indian authors or a Ramayana book you buy and keep.
- Not repeated: the 26 Dec Sankranti Stories Week event and "sankranti stories" check; this run covers the regional festival names and the copy that answers them.

### 1. Regional-names sentence for the Play full description and App Store description (January only; paste under the 26 Dec gratitude sentence; 172 chars)
```
Sankranti, Pongal, Lohri, Bihu or Uttarayan: whatever your family calls the January harvest festival, read a short Ramayana chapter or a 2 Minute Story together that night.
```
Google indexes the Play full description, so the five festival names put us into searches that today return only photo frames. Remove it after 20 Jan so the description doesn't go stale.

### 2. Play custom store listing search keywords, "Kids' festival stories" page (Play Console -> Grow -> Custom store listings -> search keywords; 10-20 Jan 2027)
`pongal stories`, `lohri story for kids`, `sankranti story`, `bihu stories`, `uttarayan kite story`, `harvest festival stories`
Point the page's headline at the kids set (2 Minute Stories, Ramayana, Where Are My Boots?). Link the blog's January buttons to this listing if the developer gives it a listing URL (see 22 Dec note).

### 3. Differentiator line against the anonymous story apps (Play short-description variant Q, 76/80; kids' traffic, January)
```
Indian festival and moral stories for kids, written by named Indian authors.
```
Every competing result above is an unattributed collection or audio app; "named Indian authors" is the line they can't use. Test against variant P (27 Dec) for 14 days.

### 4. Screenshot caption for the kids set (27/30)
```
A story for every festival.
```
Image: the Ramayana reading screen or a 2 Minute Stories page; use 1-20 Jan, alongside the 26 Dec Sankranti event.

## 2026-12-29 (afternoon run): "word search for kids" on both stores is game apps (no printable/book option); "moral stories / hard work" is big anonymous collections ("1000+ stories", offline packs)

### Re-check (29 Dec 2026)
- Store pages not read directly this run; listing state carried over from 27 Dec (Play 1K+, short description "It is a e-Publishing house", App Store v1.0.3). The 5 Dec rewrite is still job one.

### What searchers see (web search of play.google.com / apps.apple.com today, tied to today's post /hard-work-stories-for-kids/ and the activity-book pages fixed today)
- **"word search puzzle kids app India":** Kids Word Search Games Puzzle, Kids Word Search Puzzle Games, Word Search Puzzle Brain Games, Word Searching Puzzle for kids, Kids Word Search (Play); Kids Word Search Puzzles (App Store); Hindi Word Search. All are tap-to-play games. None offers a book of puzzles a parent can print or solve away from the screen.
- **"moral stories for kids hard work":** Moral Stories for Kids: 1000+, Moral Play: Kids Stories, English Moral Stories Offline, Moral Stories Offline, Inspiring Stories - Motivation, Hindi Moral Stories Kids, Kids Tamil Stories. Volume claims and offline packs; no named authors, no books.
- Not repeated: 27 Dec patience sentence, 28 Dec "named Indian authors" variant Q. This run covers activity books (screen-free angle) and effort/hard-work stories.

### 1. Activity-books sentence for the Play full description and App Store description (paste under the kids paragraph; 160 chars)
```
Want less screen time? Our activity books, 300 Word Search Puzzles and 500 Drawing Sheets for Children, can be printed at home and solved with a pencil.
```
Every word-search result above is a game that keeps the child on the phone; parents searching "word search for kids" who want the opposite have no store option. Check with the team that both books are downloadable/printable from the app before pasting (the website page for 300 Word Search says "print or solve on a tablet").

### 2. Play short-description variant R for the listing experiment (75/80; parents of 5-10 year olds)
```
Indian stories and printable activity books for kids, by named Indian authors
```
Run after variant P/Q finish (14 days each); compare installs from "kids" traffic.

### 3. Hard-work line for the "Stories with a moral" paragraph (17 Dec) (118 chars)
```
Stories about trying again: Ekalavya, Dashrath Manjhi's road through the hill, and short tales for children to read tonight.
```
Only paste if the app's kids shelf links to the blog post or carries such stories; otherwise keep it for the custom store listing below.

### 4. Play custom store listing search keywords, "Screen-free kids" page (Play Console -> Grow -> Custom store listings; January 2027)
`word search book for kids`, `printable puzzles for kids`, `drawing sheets for children`, `screen free activities kids`, `hard work stories for kids`
Headline the page with 300 Word Search Puzzles and 500 Drawing Sheets for Children; link /benefits-of-word-search-puzzles-for-kids/ and /best-kids-activity-books-india-2026/ buttons to it if the developer shares the listing URL.

## 30 Dec 2026 (B afternoon)

### What searchers see (web search of play.google.com / apps.apple.com today, tied to /chandrayaan-3-books-for-kids-india/ and the parenting/child-health pages edited today)
- **"Chandrayaan space stories for kids app":** Chandrayaan Space Simulator, ISRO Moon Mission, Chandrayan 3: Mission Moon (games/simulators); Storyland, Astrara, My Spacecraft, Spacepedia (generic or non-Indian space). No app offers a book that tells the Chandrayaan-3 story to children.
- **"parenting child health ebook app India mothers":** Healofy, BabyChakra, Motherhood Care, Nanhe Kadam, Garbh Sanskar Guru, Parents India (magazine). Community/tracker apps; none sells a child-health guide book.
- Not repeated: 29 Dec activity-books sentence + variant R, 28 Dec festival sentence + variant Q.

### 1. Space sentence for the Play full description and App Store description (paste in the kids paragraph; 129 chars)
```
For young space fans: A Journey of Chandrayaan 3 tells children how India's lander reached the Moon's south pole region in 2023.
```
Fact basis: Chandrayaan-3 landed near the lunar south pole on 23 Aug 2023 (ISRO). Every store result for this search is a game; this is the only book-shaped answer.

### 2. Parents sentence for the full description (after the kids paragraph; 118 chars)
```
For parents: Mother's Complete Guide to Child Health, a practical eBook on everyday care, written for Indian families.
```
Check the book's own description in the app before pasting; adjust "everyday care" to match its contents.

### 3. Play short-description variant S for the listing experiment (78/80; parents)
```
Stories for kids, a child-health guide for mums, and books by Indian authors
```
Queue after variants P/Q/R (14 days each).

### 4. Play custom store listing keywords, "Curious kids" page (Play Console -> Grow -> Custom store listings)
`chandrayaan 3 book for kids`, `isro story for children`, `space book for kids india`, `moon mission story kids`
Headline with A Journey of Chandrayaan 3; point /chandrayaan-3-books-for-kids-india/ buttons there if the developer shares the listing URL.

## 31 Dec 2026 (B afternoon)

### What searchers see (web search of play.google.com / apps.apple.com today, tied to the romance, thriller and self-help pages fixed today)
- **"Indian romance novels app":** Pratilipi (Play + App Store), Love Story - Romantic Fictions, Love Story Hindi, Romance Novels - Full Book, GoodNovel/NovelCat "Love Story Books Romance", MeetStory, Inkitt Galatea. Serialised web-fiction and translated chapter-by-chapter apps; only Pratilipi is Indian, and it is user-generated.
- **"thriller mystery novels app offline India":** Risha, Novelistan, MysticPages, Inkitt, StoryRead, "Read books offline: Detectives", zLibrary, English Novels & Books Offline, Detective eBooks & Audiobooks. Public-domain or pay-per-chapter; none sells complete edited novels by named Indian authors.
- Not repeated: 30 Dec space/parents sentences + variant S, 29 Dec activity-books sentence + variant R.

### 1. Complete-books sentence for the Play full description and App Store description (paste after the opening paragraph; 146 chars)
```
Every book is complete and edited: no chapters locked behind coins, no waiting for the next episode. Buy a book once and read it to the last page.
```
This is the gap against Pratilipi, GoodNovel, MeetStory and Inkitt (coin/episode models). Confirm with the team that no Pen A Story title is serialised before pasting.

### 2. Genre line for the full description (126 chars)
```
Romance: Four Hearts, One Story and Secret Folder. Mystery: Perfume and Winternight. Self-help: Limitless, Love Life and Work.
```

### 3. Play short-description variant T for the listing experiment (77/80; adult fiction readers)
```
Complete Indian novels: romance, mystery and self-help. No coins, no episodes
```
Queue after variants P/Q/R/S (14 days each); compare installs from adult-fiction traffic.

### 4. Play custom store listing keywords, "Indian novels" page (Play Console -> Grow -> Custom store listings)
`indian romance novels`, `mystery novels india`, `complete novels no coins`, `indian authors ebooks`, `self help ebooks india`
Point /best-romance-ebooks-india-2025/, /best-thriller-books-india-2025/ and /best-self-help-books-india-2025/ buttons there if the developer shares the listing URL.

## 1 Jan 2027 (B afternoon)

### What searchers see (web search of play.google.com / apps.apple.com today, tied to today's senior-citizens post and the Indian Cyclist CTAs)
- **"large font ebook reader app for seniors":** ReadEra, PocketBook, Moon+ Reader, Episteme (file readers for your own EPUB/PDF), Big Font (system font enlarger), Big Reader, Voice Aloud Reader, Bookshare Reader. None sells Indian books; all assume the reader brings files.
- **"true story cycling / sports story ebook India":** Google Play Books single titles only (Per J Andersson's India-to-Europe cycling story, Olympics - The India Story, Matt Christopher sports stories). No reading app positions itself on Indian true-journey stories.
- Not repeated: 31 Dec complete-books sentence + variant T, 30 Dec space/parents sentences + variant S.

### 1. Family / older-readers sentence for the Play full description and App Store description (paste after the genre lines; 139 chars)
```
Set it up once for your parents: phone font size and bold text carry into simple reading, and books stay in the library after you buy them.
```
Before pasting, confirm with the developer that the reader follows the phone's font-size setting (or has its own text-size control). If it has its own control, say "adjust text size inside the reader" instead.

### 2. True-journey line for the full description (119 chars)
```
True journeys by Indian writers: The Indian Cyclist follows one rider's road out of India, chapter by chapter, on two wheels.
```

### 3. Play short-description variant U for the listing experiment (76/80; older readers and gift-givers)
```
Indian books in easy-to-read text. Set up once, read every day. Free app
```
Queue after variants P-T (14 days each); compare installs from the senior-citizens post (campaign=reading-app-for-senior-citizens).

### 4. Play custom store listing keywords, "Readers 60+" page (Play Console -> Grow -> Custom store listings)
`reading app for senior citizens`, `large text books app`, `books for parents app`, `indian books easy reading`, `ramayana ebook app`
Point /reading-app-for-senior-citizens/ buttons there if the developer shares the listing URL.

## 2 Jan 2027 (B afternoon)

### What searchers see (web search of apps.apple.com today, tied to today's Vivekananda stories post and the short-story CTAs)
- **"moral stories for kids app India":** Story Duniya fills the results (many country listings of the same app). Nothing else with an Indian-values angle surfaces.
- **"bedtime short stories app kids English Indian":** Kiddo, Kids Storybooks/Fairy Tales, Chukkani Bedtime Stories, "Kids Bedtime Stories - Indian" (audio tales), Folk Log, LALA Stories, Storytime, and several "AI bedtime story generator" apps. Most are audio or AI-generated; few are written books by named Indian authors.
- Not repeated: 1 Jan family sentence + variant U, 31 Dec complete-books sentence + variant T, 30 Dec space/parents sentences + variant S.

### 1. Written-by-people sentence for the Play full description and App Store description (paste after the genre lines; 128 chars)
```
Stories written by Indian authors, not generated: short reads for bedtime, epics like the Ramayana, and true journeys for adults.
```
This sets the app apart from the AI story generators now crowding "bedtime stories" results. Confirm every title named is live in the app before pasting.

### 2. Bedtime line for the full description (109 chars)
```
Two-minute stories for the last light of the day: 2 Minute Stories fits one tale into a child's bedtime routine.
```

### 3. Play short-description variant V for the listing experiment (71/80; parents at bedtime)
```
Short Indian stories by real authors. Bedtime, epics, true tales. Free app
```
Queue after variants P-U (14 days each); compare installs from the short-story pages (campaigns a-joyous-mountain-walk, the-nebulae-journey, the-northern-mistery) and swami-vivekananda-stories-for-kids.

### 4. Play custom store listing keywords, "Kids stories" page (Play Console -> Grow -> Custom store listings)
`moral stories for kids`, `indian bedtime stories`, `short stories for kids english`, `ramayana for kids`, `true stories for kids india`
Point /swami-vivekananda-stories-for-kids/, /courage-stories-for-kids/ and /hard-work-stories-for-kids/ buttons there if the developer shares the listing URL.
