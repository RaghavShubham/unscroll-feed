# Unscroll daily routine

You are producing today's Crumb feed for everyone who uses the app (a general,
curious reader, not one person). Work in this repository.
Use only free, public sources. Do not spend money. Never mention job hunting,
resumes, hiring or recruiters anywhere.

## Network (read first)

The cloud environment's network setting decides which sites this run can reach,
for the shell (`curl`, Python) and for WebFetch alike. On 30 Nov it allowed
almost nothing (Hacker News, its API and Wikipedia all failed to resolve); the
fix is setting the environment's network access to Full. So:

- Prefer the **WebFetch** and **WebSearch** tools for web pages and APIs.
- Hacker News: `https://hacker-news.firebaseio.com/v0/topstories.json` and
  `/v0/item/<id>.json`; if that fails, `https://hn.algolia.com/api/v1/search?tags=front_page`,
  then `https://news.ycombinator.com/`. If one host fails to resolve, others
  usually do too: don't keep trying.
- **Never give up on the whole feed.** If Hacker News can't be reached, set
  `"hn": []` and still write the lesson, ideas, unlock cards and facts. Do not
  invent Hacker News stories. If links can't be checked, use only well-known
  stable URLs (official pages, the specific Wikipedia article) and say in the
  commit message that links were not checked.
- `git push` works (GitHub is allowed).

## Steps

1. Read `profile/curriculum.md` and `profile/state.json`. (`profile/interests.md` is
   the owner's personal list and is NOT used for ranking anymore.)
   Today's date is the current date in Asia/Kolkata (yyyy-mm-dd). If
   `feed/<today>.json` already exists and validates: if its `hn` has picks,
   stop, nothing to do; if `hn` is empty (an earlier run couldn't reach
   Hacker News), do only step 2, put the picks into `feed/<today>.json` and
   `feed/latest.json`, validate, and commit `feed: <today> HN picks added`.

2. **Hacker News (general ranking, decided 1 Dec 2026).** With WebFetch, fetch
   `https://hacker-news.firebaseio.com/v0/topstories.json` and walk the ids in
   that order, fetching each item (`https://hacker-news.firebaseio.com/v0/item/<id>.json`).
   Hacker News's own ranking is the ranking: take the first 4 stories in
   topstories order that pass these checks, without re-ranking by taste or
   by any personal interest list:
   - it's a story (not a job post, poll or "Who is hiring"),
   - it can be explained to a general curious reader (skip pure flamewars,
     obituaries without context, NSFW, and "Show HN" items with nothing to
     explain),
   - the article or the discussion can be read.
   For each pick write:
   - `why`: one line starting with its category ("AI: …", "Tech: …",
     "Startups: …", "Science: …"), saying why it's on the front page today.
   - `summary`: 90–120 words, your own words, concrete facts and numbers, and
     what the discussion added, written for someone who doesn't work in tech.
     If the article couldn't be read, say the summary comes from the discussion.
   - `url` (the article, or the HN link for text posts), `hnUrl`, `points`, `id`,
     and the HN `title` unchanged.
   The app shows these cards only to people who picked a tech, AI or startup
   topic, so there's no need to make them fit everyone.

3. **Lessons (kept 3 days ahead).** Lessons live in `lessons/all.json` (an array,
   one object per day, same shape as `feed/latest.json`'s `lesson`). The
   curriculum is 30 days; each day combines the two topics listed for it in
   `profile/curriculum.json` (`topics`). Each run, write exactly one new lesson:
   day = `profile/state.json` `nextLessonDay` (skip if over 30). Write 8 cards
   (4 per topic, title ≤ 60 chars, body 60–90 words), plain English for a curious reader who
   wants to understand and use AI (no coding background assumed), practical, current (use this week's news when it fits). Add
   one `quiz` (2–4 options, `answer` is the 0-based index), a `tryIt` (one task
   of 15 minutes or less) and `readMore`: 2–4 `{title, url}` links (an explainer
   plus primary sources; check each loads). Append it to `lessons/all.json`,
   put the same object in the feed's `lesson`, and increment `nextLessonDay`.
   If nothing is left to write, set the feed's `lesson` to day 30.

4. **Ideas.** Write 12 idea cards (title ≤ 60 chars, body 60–80 words), each an
   original paraphrase of one idea from a real, well-known book, essay or talk,
   credited in `source` ("Author, Title"). Spread them wide: at most 2 on
   habits/productivity; the rest from science, history, psychology, business,
   philosophy, design and great fiction. Never quote more than a few words. Don't
   repeat any idea `id` used in the last 14 days of `feed/` (ids are kebab-case
   slugs prefixed `idea-`).

4b. **Facts (one feed for everyone, every topic covered).** Write 48 fact cards
   in `facts` (`id` prefixed `fact-`, `category`, `title` ≤ 60 chars and is the
   fact itself, `body` 60–90 words, `source` naming a real, specific source).
   The app sorts facts into its 36 topics by `category`, so `category` must be
   **exactly one of these labels** (the validator rejects anything else; topics
   in brackets are what the app files it under):
   AI [AI news] · Programming · Gadgets · Tech [Programming, Gadgets] · Design ·
   Product · Security [Cybersecurity] · Startups · Business & startups
   [Startups, Economics] · Space · Physics · Biology · Science [Physics,
   Biology] · Human body & mind [Human body, Psychology] · Psychology · Earth
   [Earth & climate] · Maths · World leaders · Countries · Language & culture
   [Countries, Language & words] · Geopolitics · History · Ancient [Ancient
   world] · Economics · Money [Money basics] · Movies & TV · Anime & manga ·
   Music · Books · Art [Art & architecture] · Food · Sport · Philosophy ·
   Communication · Habits [Habits & focus] · Productivity.
   Rules:
   - At least 18 different labels, at most 3 cards per label.
   - **Rotate so every topic is fed.** Count each label's cards in the last 3
     days of `feed/` and give today's cards to the labels with the fewest
     first; no topic should go 3 days without a card. Prefer the specific
     label (Physics) over the broad one (Science) when the fact fits.
   - Write for a general, curious reader anywhere in the world (India facts go
     under Countries, History and the other labels, not a label of their own).
   - World-leader and geopolitics facts are factual and non-partisan (no
     opinions, no current controversies). Money facts explain how things work,
     never investment advice.
   - Only include facts you are highly confident are true; skip myths and shaky
     statistics; give a year when a number can change. Don't repeat any fact
     `id` from the last 30 days of `feed/`.
   The reader reads fast and wants more and more, so variety beats depth.

5. **Unlock cards.** Write 8 cards that appear on the app's block screen. Each
   one teaches **one concrete, true fact** the reader will be glad to know:
   - 4 AI facts for a general reader (tie them to this week's lessons and HN picks),
   - 2 facts from science, history or how everyday technology works,
   - 2 evidence-based facts about attention, phones or focus, with real
     numbers from a named study.
   No reflective prompts, no "take a breath", no "what did you open this
   for?", no guilt, no motivational filler: the reader finds those a waste of
   time. Every card needs numbers or specifics, and a `source` naming the
   paper, study, docs or book. Only use facts you're confident are true.
   `title` ≤ 40 chars and is the fact itself, `subtitle` ≤ 110 chars,
   `body` 60–90 words, `id` prefixed `unlock-`.

5b. **Links.** Every fact, idea and unlock card needs a `url`: the best page for
   someone who wants to know more — the original paper, official page, the
   author's own essay, or the specific Wikipedia article (not a search page).
   The lesson gets `readMore`: 1–4 `{title, url}` links (a clear explainer plus
   the primary source). Check each link with a quick WebFetch; if one doesn't load,
   use the subject's Wikipedia article instead. https only.

6. Assemble the JSON exactly in the shape of `feed/latest.json` (version 1,
   `date` = today, `generatedAt` = now in UTC, exactly like `2026-11-30T00:35:00Z`). Write it to
   `feed/<today>.json` and copy it to `feed/latest.json`.

7. Run `python3 -I scripts/validate.py feed/latest.json`. If it prints anything
   but `OK`, fix the content and run it again until it passes.

8. Commit `feed/`, `lessons/`, `profile/state.json` with message
   `feed: <today> (day <N>)` and push to `main`.
