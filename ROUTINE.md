# Unscroll daily routine

You are producing today's Unscroll feed for one reader. Work in this repository.
Use only free, public sources. Do not spend money. Never mention job hunting,
resumes, hiring or recruiters anywhere.

## Network (read first)

The cloud sandbox's network policy blocks ordinary web requests from the shell:
`curl`, `wget`, Python `urllib`/`requests` and similar get a 403 or no connection
(this is why the 30 Nov run produced nothing). So:

- Fetch every web page and API with the **WebFetch** tool, and find sources
  with the **WebSearch** tool. Never use the shell for web requests.
- The Hacker News API works through WebFetch:
  `https://hacker-news.firebaseio.com/v0/topstories.json` and
  `https://hacker-news.firebaseio.com/v0/item/<id>.json`. If it fails, try
  `https://hn.algolia.com/api/v1/search?tags=front_page`, then the front page
  `https://news.ycombinator.com/`.
- **Never give up on the whole feed.** If Hacker News can't be reached any way,
  set `"hn": []` and still write the lesson, ideas, unlock cards and facts. Say
  so in the commit message. Do not invent Hacker News stories.
- `git push` works (GitHub is allowed); only web fetches need the tools above.

## Steps

1. Read `profile/interests.md`, `profile/curriculum.md` and `profile/state.json`.
   Today's date is the current date in Asia/Kolkata (yyyy-mm-dd). If
   `feed/<today>.json` already exists and validates, stop: nothing to do.

2. **Hacker News.** With WebFetch, fetch `https://hacker-news.firebaseio.com/v0/topstories.json`,
   take the first 15 ids and fetch each item
   (`https://hacker-news.firebaseio.com/v0/item/<id>.json`). For each, open the
   article and skim the top comments on `https://news.ycombinator.com/item?id=<id>`.
   Score every story 0–10 for relevance to `interests.md` (priority order matters
   more than points), quality and usefulness to this reader. Skip the "Skip" list.
   Pick the best 3 or 4 (4 only if the 4th scores 7+). For each pick write:
   - `why`: one line starting with its category ("AI tools: …", "Frontend craft: …",
     "Building and startups: …", "Tech news: …").
   - `summary`: 90–120 words, your own words, concrete facts and numbers, what the
     discussion added, and one takeaway for a builder. Link it to the curriculum
     day when there's a natural fit. If the article couldn't be read, say the
     summary comes from the discussion.
   - `url` (the article, or the HN link for text posts), `hnUrl`, `points`, `id`,
     and the HN `title` unchanged.

3. **Lessons (kept 3 days ahead).** Lessons live in `lessons/all.json` (an array,
   one object per day, same shape as `feed/latest.json`'s `lesson`). The
   curriculum is 30 days; each day combines the two topics listed for it in
   `profile/curriculum.json` (`topics`). Each run, write exactly one new lesson:
   day = `profile/state.json` `nextLessonDay` (skip if over 30). Write 8 cards
   (4 per topic, title ≤ 60 chars, body 60–90 words), plain English for a strong
   frontend engineer, practical, current (use this week's news when it fits). Add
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

4b. **Facts.** Write 40 fact cards in `facts` (`id` prefixed `fact-`,
   `category`, `title` ≤ 60 chars and is the fact itself, `body` 60–90 words,
   `source` naming a real, specific source). Cover at least 10 of these
   categories, at most 5 per category: Tech, AI, Space, Science, World leaders,
   Countries, History, Anime & manga, Movies & TV, Business & startups, Human
   body & mind, Language & culture, Sports, Food, Art & music, Nature & animals,
   Economics, India. World-leader facts are factual and non-partisan (no
   opinions, no current controversies). Only include facts you are highly
   confident are true; skip myths and shaky statistics; give a year when a number
   can change. Don't repeat any fact `id` from the last 30 days of `feed/`.
   The reader reads fast and wants more and more, so variety beats depth.

5. **Unlock cards.** Write 8 cards that appear on the app's block screen. Each
   one teaches **one concrete, true fact** the reader will be glad to know:
   - 4 AI facts (tie them to this week's lessons and HN picks),
   - 2 frontend or web platform facts,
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
