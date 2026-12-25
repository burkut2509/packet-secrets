#!/usr/bin/env python3
"""Warn when an nba spec repeats an earlier topic (night studio 2026-12-25).

    python3 nba/check_dupes.py nba/episodes/<id>/spec.json [...]   # check specs
    python3 nba/check_dupes.py --text "Basketbol topu neden turuncu?"  # check an idea before writing it
    python3 nba/check_dupes.py --all                                   # every spec vs the ones before it

Compares the key words of the spec's title (+ `topic`, if any) with the titles of all OTHER nba specs and the
`topic`/`title` of every entry in nba/topics.json `done`. Two or more shared key words = WARNING (exit 1).
Key words: lower-cased (Turkish rules), punctuation and generic words removed, Turkish suffixes folded by
comparing the first 5 letters ("Kahverengiydi" == "kahverengi"), numbers of 2+ digits kept as-is.
nba/render.py calls warn() before the voice step. Rule: nba/RUNBOOK.md "Never repeat a posted topic".
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STOP = set("""
nba basketbol basketbolu basketbolda basketbolun neden nasıl niye kim kimdi ne nedir nereden ilk son en bir iki üç
dört beş tek her çok daha mi mı mu mü ve ile ya da de da ki bu şu o için gibi kadar sonra önce oldu olan oldu oldu
olur olmak yıl yılda yılı yıllık kez kere kural kuralı kuralları kuralı oyuncu oyuncusu oyuncular takım takımı maç maçı
maçta maçında sezon sezonda sayı sayılı sayıyı rekor rekoru tarihin tarihi tarihinde hiç asla var yok değil
neden? kim? gerçek aslında hikâyesi hikayesi ama hem bile hâlâ zaten geri draft draftı draftında sıra sırada sıradan seçildi
""".split())

def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()

def keywords(text):
    out = set()
    text = re.sub(r"all[- ]star", "allstar", tr_lower(text or ""))  # one name, not two key words
    for w in re.findall(r"[0-9]+(?:[-,.][0-9]+)*|[^\W\d_]+", text):
        if w in STOP: continue
        if w[0].isdigit():
            if len(w) >= 2: out.add(w)
            continue
        if len(w) < 3: continue
        out.add(w[:5])
    return out

def corpus(skip_ids=(), own_title=None):
    """[(label, keywords)] for every earlier nba spec and every done topic."""
    items = []
    for p in sorted((ROOT / "episodes").glob("*/spec.json")):
        if p.parent.name in skip_ids or p.parent.name.startswith("test-"): continue
        try: s = json.loads(p.read_text())
        except Exception: continue
        t = s.get("youtube", {}).get("title", "")
        items.append((f"spec {p.parent.name}: {t}", keywords(t + " " + s.get("topic", "")), p.parent.name))
    try: done = json.loads((ROOT / "topics.json").read_text()).get("done", [])
    except Exception: done = []
    for e in done:
        if e.get("id") in skip_ids: continue
        if own_title and e.get("title") == own_title: continue  # the spec's own `done` entry (some have no id)
        txt = f"{e.get('title', '')} {e.get('topic', '')}"
        items.append((f"done {e.get('id') or e.get('date', '?')}: {e.get('title') or e.get('topic', '')}", keywords(txt), e.get("id")))
    return items

def matches(text, skip_ids=(), before=None, own_title=None):
    kw = keywords(text); hits = []
    for label, k, eid in corpus(skip_ids, own_title):
        if before and eid and eid >= before: continue
        common = kw & k
        if len(common) >= 2: hits.append((label, sorted(common), eid))
    return hits

def warn(spec, spec_id=None):
    """Print WARNING lines for a loaded spec; return the number of matches."""
    t = spec.get("youtube", {}).get("title", "") + " " + spec.get("topic", "")
    sid = spec_id or spec.get("id")
    hits = matches(t, skip_ids={sid} if sid else (), own_title=spec.get("youtube", {}).get("title"))
    seen = set()
    for label, common, eid in hits:  # a spec and its `done` entry count once
        if (eid or label) in seen: continue
        seen.add(eid or label)
        print(f"WARNING: possible duplicate topic, shares {', '.join(common)} with {label}", flush=True)
    return len(seen)

def main(args):
    n = 0
    if args[:1] == ["--text"]:
        seen = set()
        for label, common, eid in matches(" ".join(args[1:])):
            if (eid or label) in seen: continue
            seen.add(eid or label)
            print(f"WARNING: shares {', '.join(common)} with {label}"); n += 1
    elif args[:1] == ["--all"]:
        for p in sorted((ROOT / "episodes").glob("*/spec.json")):
            if p.parent.name.startswith("test-"): continue
            s = json.loads(p.read_text())
            t = s.get("youtube", {}).get("title", "") + " " + s.get("topic", "")
            for label, common, _ in matches(t, skip_ids={p.parent.name}, before=p.parent.name):
                if label.startswith("spec "):
                    print(f"{p.parent.name} ({s['youtube']['title']}) ~ {label} [{', '.join(common)}]"); n += 1
    else:
        for a in args:
            p = Path(a); n += warn(json.loads(p.read_text()), p.parent.name)
    return 1 if n else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
