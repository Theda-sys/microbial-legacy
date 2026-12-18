"""Fill DOIs from Crossref. Run locally: python3 tools/resolve_dois.py
Writes the best match + similarity into refs.js. Only matches with similarity >= 0.9 get a DOI;
review every one by eye before publishing."""
import json, re, difflib, time, urllib.parse, urllib.request
F = "refs.js"
txt = open(F, encoding="utf-8").read()
data = json.loads(re.search(r"=\s*(\{.*\})\s*;", txt, re.S).group(1))
cache = {}
for k, lst in data.items():
    for r in lst:
        key = r["t"]
        if key in cache:
            r["doi"], r["match"] = cache[key]; continue
        q = urllib.parse.urlencode({"query.bibliographic": r["t"] + " " + r["a"].split(",")[0], "rows": 1, "select": "DOI,title,issued"})
        try:
            with urllib.request.urlopen("https://api.crossref.org/works?" + q, timeout=20) as f:
                it = json.load(f)["message"]["items"]
        except Exception as e:
            print("ERR", r["t"][:50], e); continue
        if it:
            t2 = (it[0].get("title") or [""])[0]
            sim = difflib.SequenceMatcher(None, r["t"].lower(), t2.lower()).ratio()
            r["match"] = round(sim, 2); r["doi"] = it[0]["DOI"] if sim >= 0.9 else None
            print(f"{sim:.2f}  {r['doi']}  {r['t'][:60]}")
        cache[key] = (r.get("doi"), r.get("match"))
        time.sleep(0.5)
open(F, "w", encoding="utf-8").write("window.REFS = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
