"""Record a processed feed topic in tools/feed-state.json and tools/feed-log.json.
Usage: python3 -I tools/feedlog.py <ID> "<batch>" "<category folder>" "<topic>" [clip-mtime ...]"""
import json, sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = "https://ccg-global.github.io/CCG.Digital/"
cid, batch, catdir, topic = sys.argv[1:5]; mt = [int(float(x)) for x in sys.argv[5:]]
import cases
c = next(x for x in cases.CASES if x["id"] == cid)
src = f"Desktop\\CCG Feeds\\CCG Stories - Feeding case studies\\{batch}\\{catdir}\\EN|AR\\{topic} NN.mp4"
st_p, lg_p = os.path.join(HERE, "feed-state.json"), os.path.join(HERE, "feed-log.json")
st = json.load(open(st_p)) if os.path.exists(st_p) else {}
lg = json.load(open(lg_p)) if os.path.exists(lg_p) else []
key = f"{batch}/{catdir}/{topic}"
st[key] = {"id": cid, "status": "done", "max_mtime": max(mt) if mt else None}
now = datetime.datetime.now(ZoneInfo("Europe/Budapest")).strftime("%Y-%m-%d %H:%M")
lg.append({"when": now, "batch": batch, "category": catdir, "topic": topic, "source": src, "id": cid, "title": c["title"],
           "brief": BASE + f"case-files/{c['cat']}/{c['slug']}.html", "case_study": BASE + f"case-studies/{c['cat']}/{c['slug']}.html"})
json.dump(st, open(st_p, "w"), indent=1, ensure_ascii=False); json.dump(lg, open(lg_p, "w"), indent=1, ensure_ascii=False)
print("logged", key)
