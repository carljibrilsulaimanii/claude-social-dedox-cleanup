"""Find posts in an X (Twitter) archive that match keyword lists, for review before deletion.

Usage:
    python -I x_archive_triage.py <archive>/data/tweets.js data.json
    python -I x_archive_triage.py tweets.js out.json --terms terms.json
    python -I x_archive_triage.py tweets.js out.json --strong "trump|biden" --weak "president"

Output: a JSON list, newest first, one object per matching post:
    i  post id          d  date (YYYY-MM-DD)     k  post | reply | repost
    t  text, t.co links expanded                 s  strong matches     w  weak matches
Python standard library only. Reads the archive; changes nothing on X.
"""
import argparse
import html
import json
import re
import sys
from datetime import datetime

STRONG = (
    r"trump|biden|obama|hillary|clinton|\bmaga\b|democrat|republican|\bgop\b|\bdems?\b|"
    r"election|\bvot(e|ed|ing|er)s?\b|congress|senat|potus|liberal|conservative|kamala|"
    r"\bharris\b|pence|bernie|sanders|impeach|\bpolice|\bblm\b|black lives|protest|abortion|"
    r"pro.?life|pro.?choice|gun control|\bnra\b|immigra|border wall|kaepernick|socialis|"
    r"communis|fox news|\bcnn\b|msnbc|mcconnell|pelosi|\baoc\b|desantis|fauci|lockdown|"
    r"white supremac|racis|politic|\bwoke\b|antifa|capitol|insurrection|putin|ukrain|israel|"
    r"palestin|gaza|netanyahu|supreme court|scotus|roe v|governor|legislat|reparation|"
    r"\b1619\b|\bcrt\b|critical race"
)
WEAK = r"president|\bcops?\b|\bice\b|vaccin|\bmask|government|mayor|\bbill\b|tax(es)?\b|welfare"


def load_posts(path):
    raw = open(path, encoding="utf-8").read()
    data = json.loads(raw[raw.index("["):])  # strip "window.YTD.tweets.part0 = "
    return [d.get("tweet", d) for d in data]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tweets_js", help="path to data/tweets.js from the extracted archive")
    ap.add_argument("out", help="output JSON file")
    ap.add_argument("--strong", help="regex for strong matches (replaces the default)")
    ap.add_argument("--weak", help="regex for weak matches (replaces the default)")
    ap.add_argument("--terms", help='JSON file {"strong": "...", "weak": "..."}')
    a = ap.parse_args()

    strong, weak = STRONG, WEAK
    if a.terms:
        t = json.load(open(a.terms, encoding="utf-8"))
        strong, weak = t.get("strong", strong), t.get("weak", weak)
    strong, weak = a.strong or strong, a.weak or weak
    rs, rw = re.compile(strong, re.I), re.compile(weak, re.I)

    posts = load_posts(a.tweets_js)
    out = []
    kinds = {"post": 0, "reply": 0, "repost": 0}
    for p in posts:
        txt = p.get("full_text", p.get("text", ""))
        s = sorted({m.group(0).lower() for m in rs.finditer(txt)})
        w = sorted({m.group(0).lower() for m in rw.finditer(txt)})
        if not s and not w:
            continue
        ent = p.get("entities", {}) or {}
        for u in ent.get("urls", []) or []:
            txt = txt.replace(u["url"], u.get("expanded_url", u["url"]))
        for m in ent.get("media", []) or []:
            txt = txt.replace(m["url"], "[media]")
        k = "repost" if txt.startswith("RT @") else ("reply" if p.get("in_reply_to_status_id_str") else "post")
        kinds[k] += 1
        d = datetime.strptime(p["created_at"], "%a %b %d %H:%M:%S %z %Y").strftime("%Y-%m-%d")
        out.append({"i": p["id_str"], "d": d, "k": k, "t": html.unescape(txt), "s": s, "w": w})

    out.sort(key=lambda x: x["d"], reverse=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    n_strong = sum(1 for x in out if x["s"])
    print(f"{len(posts)} posts read; {len(out)} matched ({n_strong} strong, {len(out) - n_strong} weak only); "
          f"{kinds['post']} posts, {kinds['reply']} replies, {kinds['repost']} reposts -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
