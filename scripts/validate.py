#!/usr/bin/env python3
"""Validate an Unscroll feed file. Standard library only. Usage: validate.py feed/latest.json"""
import json, re, sys

def fail(msg):
    print(f"INVALID: {msg}"); sys.exit(1)

def need(obj, key, typ, where):
    if key not in obj: fail(f"{where}.{key} missing")
    if not isinstance(obj[key], typ) or (typ is int and isinstance(obj[key], bool)): fail(f"{where}.{key} should be {typ.__name__}")
    if typ is str and not obj[key].strip(): fail(f"{where}.{key} is empty")
    return obj[key]

SOFT = re.compile(r"(take (a|one) (deep )?breath|what did you open|how do you feel|name (it|the feeling)|before you unlock|ask yourself)", re.I)
# Fact categories the app (UnscrollKit Topics.ids(forCategory:)) files under its 36 topics: a topic id
# (case-insensitive) or one of its aliases. Anything else reaches only people who get the odd surprise card.
CATEGORIES = {
    "AI", "Programming", "Gadgets", "Tech", "Design", "Product", "Security", "Startups", "Business & startups",
    "Space", "Physics", "Biology", "Science", "Human body & mind", "Psychology", "Earth", "Maths",
    "World leaders", "Countries", "Language & culture", "Geopolitics", "History", "Ancient", "Economics", "Money",
    "Movies & TV", "Anime & manga", "Music", "Books", "Art", "Food", "Sport", "Philosophy",
    "Communication", "Habits", "Productivity",
}
BANNED = re.compile(r"\b(resume|résumé|job hunt|job search|hiring|who'?s hiring|recruiter|job opening)\b", re.I)

def main(path):
    f = json.load(open(path))
    if need(f, "version", int, "feed") != 1: fail("version must be 1")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", need(f, "date", str, "feed")): fail("date must be yyyy-mm-dd")
    # Must match what the app's decoder accepts: full date-time with a zone, e.g. 2026-11-30T00:35:00Z
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})", need(f, "generatedAt", str, "feed")):
        fail("generatedAt must look like 2026-11-30T00:35:00Z")
    l = need(f, "lesson", dict, "feed")
    need(l, "day", int, "lesson"); need(l, "title", str, "lesson"); need(l, "tryIt", str, "lesson")
    cards = need(l, "cards", list, "lesson")
    if not 4 <= len(cards) <= 8: fail("lesson needs 4-8 cards")
    for i, c in enumerate(cards): need(c, "title", str, f"lesson.cards[{i}]"); need(c, "body", str, f"lesson.cards[{i}]")
    q = need(l, "quiz", dict, "lesson"); need(q, "q", str, "quiz")
    opts = need(q, "options", list, "quiz")
    if not 2 <= len(opts) <= 4: fail("quiz needs 2-4 options")
    if not all(isinstance(o, str) and o.strip() for o in opts): fail("quiz options must be non-empty strings")
    if not 0 <= need(q, "answer", int, "quiz") < len(opts): fail("quiz.answer out of range")
    hn = need(f, "hn", list, "feed")
    # 3-4 picks; 0 only when Hacker News could not be reached (ROUTINE.md, Network)
    if len(hn) not in (0, 3, 4): fail("hn needs 3-4 picks (or 0 if HN was unreachable)")
    for i, h in enumerate(hn):
        need(h, "id", int, f"hn[{i}]"); need(h, "points", int, f"hn[{i}]")
        for k in ("title", "url", "hnUrl", "why", "summary"): need(h, k, str, f"hn[{i}]")
        if not h["url"].startswith("http") or not h["hnUrl"].startswith("https://news.ycombinator.com/"): fail(f"hn[{i}] bad url")
    ideas = need(f, "ideas", list, "feed")
    if len(ideas) != 12: fail("ideas needs exactly 12")
    for i, x in enumerate(ideas):
        for k in ("id", "title", "body", "source"): need(x, k, str, f"ideas[{i}]")
    un = need(f, "unlock", list, "feed")
    if len(un) != 8: fail("unlock needs exactly 8")
    for i, u in enumerate(un):
        for k in ("id", "title", "subtitle", "body", "source"): need(u, k, str, f"unlock[{i}]")
        if SOFT.search(u["title"] + " " + u["subtitle"] + " " + u["body"]):
            fail(f"unlock[{i}] reads like a reflective prompt; unlock cards must teach a fact")
        if len(u["title"]) > 40: fail(f"unlock[{i}].title over 40 chars")
        if len(u["subtitle"]) > 110: fail(f"unlock[{i}].subtitle over 110 chars")
    def need_url(x, where):
        u = need(x, "url", str, where)
        if not u.startswith("https://"): fail(f"{where}.url must be https")
    for i, x in enumerate(ideas): need_url(x, f"ideas[{i}]")
    for i, u in enumerate(un): need_url(u, f"unlock[{i}]")
    links = l.get("readMore", [])
    if not isinstance(links, list) or not 1 <= len(links) <= 4: fail("lesson.readMore needs 1-4 links")
    for i, x in enumerate(links): need(x, "title", str, f"lesson.readMore[{i}]"); need_url(x, f"lesson.readMore[{i}]")
    facts = f.get("facts", [])
    if not isinstance(facts, list) or len(facts) < 40: fail("facts needs at least 40 cards")
    cats = {}
    for i, x in enumerate(facts):
        for k in ("id", "category", "title", "body", "source"): need(x, k, str, f"facts[{i}]")
        if len(x["title"]) > 60: fail(f"facts[{i}].title over 60 chars")
        if x["category"] not in CATEGORIES: fail(f"facts[{i}].category {x['category']!r} is not one of ROUTINE.md's labels")
        need_url(x, f"facts[{i}]")
        cats[x["category"]] = cats.get(x["category"], 0) + 1
    if len(cats) < 15: fail(f"facts must span at least 15 categories, got {len(cats)}")
    over = [c for c, n in cats.items() if n > 4]
    if over: fail(f"at most 3-4 facts per category, too many in: {', '.join(over)}")
    ids = [x["id"] for x in ideas] + [u["id"] for u in un] + [x["id"] for x in facts]
    if len(ids) != len(set(ids)): fail("idea/unlock ids must be unique")
    m = BANNED.search(json.dumps(f, ensure_ascii=False))
    if m: fail(f"banned topic word found: {m.group(0)!r}")
    print("OK")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "feed/latest.json")
