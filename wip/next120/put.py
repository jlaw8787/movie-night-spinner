"""Put next120 packs into the data: python3 wip/next120/put.py wip/next120/packs/<slug>.json ...
Runs wip/next100/pack.py put (films, keyed files, recipes, recipes2, diet, house lines, series, rollout), then trivia,
quote-list, film-set-year, DRY_FILMS in app.js, and the TMDB pieces from wip/next120/tmdb.json (posters, ratings, trailers,
where to watch, TMDB ids, stills, logos, genres)."""
import json, re, sys, pathlib, importlib.util
R = pathlib.Path(__file__).resolve().parents[2]; D = R / "data"
spec = importlib.util.spec_from_file_location("p100", R / "wip/next100/pack.py"); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
paths = sys.argv[1:]; P.put(paths)
# the rollout keeps one row per film on the wheel (main still had Kicking & Screaming, swapped for Hall Pass in review 33)
ro_p = R / "menu-artwork-rollout.json"; ro = json.load(open(ro_p)); have = {f"{x['title']} ({x['year']})" for x in json.load(open(D / "films.json"))}
ro["films"] = [x for x in ro["films"] if x["id"] in have]; ro["total"] = len(ro["films"]); json.dump(ro, open(ro_p, "w"), ensure_ascii=False, indent=2)
packs = [json.load(open(p)) for p in paths]
tv = json.load(open(D / "trivia.json")); ql = json.load(open(D / "quote-list.json")); sy = json.load(open(D / "film-set-year.json"))
for p in packs:
    fid = p["id"]; tv[fid] = p["trivia"]
    if p.get("quotes"): ql[fid] = p["quotes"]
    else: ql.pop(fid, None)
    if p.get("set-year"): sy[fid] = p["set-year"]
    else: sy.pop(fid, None)
json.dump(tv, open(D / "trivia.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(ql, open(D / "quote-list.json", "w"), ensure_ascii=False, indent=1)
json.dump(dict(sorted(sy.items())), open(D / "film-set-year.json", "w"), ensure_ascii=False, indent=0)
# DRY_FILMS in app.js
a = (R / "app.js").read_text(encoding="utf-8"); m = re.search(r"const DRY_FILMS=(\[.*?\]);", a)
dry = json.loads(m.group(1))
for p in packs:
    if p.get("dry") and p["id"] not in dry: dry.append(p["id"])
    if not p.get("dry") and p["id"] in dry: dry.remove(p["id"])
dry.sort(key=lambda x: x.lower()); a = a[:m.start(1)] + json.dumps(dry, ensure_ascii=False, separators=(",", ":")) + a[m.end(1):]
(R / "app.js").write_text(a, encoding="utf-8")
# TMDB pieces
T = json.load(open(R / "wip/next120/tmdb.json"))
def js_map(path, var):
    s = open(path, encoding="utf-8").read(); mm = re.search(r"const " + var + r"=(\{.*?\});", s, re.S); return s, json.loads(mm.group(1)), mm
def js_put(path, var, data):
    s, _, mm = js_map(path, var); s = s[:mm.start(1)] + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + s[mm.end(1):]; open(path, "w", encoding="utf-8").write(s)
AU = {"G", "PG", "M", "MA15+", "R18+", "X18+"}; US2AU = {"G": "G", "PG": "PG", "PG-13": "M", "R": "MA15+", "NC-17": "R18+"}
_, posters, _ = js_map(R / "tmdb-posters.js", "TMDB_POSTERS"); _, ratings, _ = js_map(R / "ratings.js", "RATINGS")
_, trailers, _ = js_map(R / "trailers.js", "TRAILERS"); _, provs, _ = js_map(R / "providers.js", "PROVIDERS")
ids = json.load(open(D / "tmdb-ids.json")); stills = json.load(open(D / "film-stills.json")); logos = json.load(open(D / "film-logos.json")); genres = json.load(open(D / "film-genres.json"))
for p in packs:
    fid = p["id"]; t = T[fid]; ids[fid] = t["id"]
    if t.get("poster"): posters[fid] = t["poster"]
    else: print("CHECK no poster", fid)
    c = (t.get("cert") or "").replace(" ", ""); ratings[fid] = c if c in AU else US2AU.get(c, "")
    trailers[fid] = t.get("trailer") or ""; pv = json.loads(json.dumps(t.get("providers") or {"t": t["id"]}))
    if "Horror" not in (t.get("genres") or []):  # horror-only services only on horror films (tests/providers.test.cjs)
        for k in ("s", "r", "b"):
            if k in pv: pv[k] = [x for x in pv[k] if x[0] not in ("Bloodstream", "Shudder")]
    provs[fid] = pv
    if t.get("stills"): stills[fid] = t["stills"]
    if t.get("logo"): logos[fid] = t["logo"]
    genres[fid] = t.get("genres") or []
js_put(R / "tmdb-posters.js", "TMDB_POSTERS", posters); js_put(R / "ratings.js", "RATINGS", ratings)
js_put(R / "trailers.js", "TRAILERS", trailers); js_put(R / "providers.js", "PROVIDERS", provs)
json.dump(ids, open(D / "tmdb-ids.json", "w"), ensure_ascii=False, indent=1)
for name, d in (("film-stills", stills), ("film-logos", logos)): json.dump(d, open(D / f"{name}.json", "w"), ensure_ascii=False, indent=0)
json.dump(genres, open(D / "film-genres.json", "w"), ensure_ascii=False, indent=0, sort_keys=True)
print("extras put for", len(packs))
