"""Construit garde.json à partir de sources/*.txt. Lancer : python3 garde/build.py"""
import json, re, unicodedata, pathlib, sys
here = pathlib.Path(__file__).parent
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
entries, seen, errs = [], {}, []
for f in sorted((here / "sources").glob("*.txt")):
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"): continue
        parts = line.split("|")
        if len(parts) != 5: errs.append(f"{f.name}:{n} colonnes"); continue
        name, country, region, garde, aliases = parts
        g = {}
        for item in garde.split(";"):
            m = re.fullmatch(r"(R|B|Ro|L|E) (\d+)-(\d+)", item.strip())
            if not m or int(m[2]) > int(m[3]): errs.append(f"{f.name}:{n} garde '{item}'"); continue
            g[m[1]] = [int(m[2]), int(m[3])]
        names = [name] + [a.strip() for a in aliases.split(",") if a.strip()]
        keys = []
        for x in names:
            k = norm(x)
            if k in seen and seen[k] != name: errs.append(f"{f.name}:{n} doublon '{x}' (déjà {seen[k]})")
            seen.setdefault(k, name); keys.append(k)
        entries.append({"n": name, "c": country, "r": region, "g": g, "k": keys})
if errs: print("\n".join(errs)); sys.exit(1)
out = {"version": 1, "source": "Synthèse de guides publics de millésimes et de garde, à titre indicatif. Années après le millésime : [début, fin].", "entries": entries}
(here.parent / "boire-en-priorite" / "garde.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(len(entries), "appellations,", len(seen), "noms reconnus,", sum(len(e["g"]) for e in entries), "couples appellation-couleur")
