# Remplace les pochettes de compilation par celles de l'album d'origine
import json, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
P = {"Bohemian Rhapsody":"A Night At The Opera","Dancing Queen":"Arrival","Stayin' Alive":"Saturday Night Fever","Back In Black":"Back In Black","Billie Jean":"Thriller",
"Sweet Dreams (Are Made of This)":"Sweet Dreams","Take On Me":"Hunting High and Low","Never Gonna Give You Up":"Whenever You Need Somebody","Smells Like Teen Spirit":"Nevermind",
"Wannabe":"Spice","One More Time":"Discovery","Hips Don't Lie":"Oral Fixation","Poker Face":"The Fame","Crazy In Love":"Dangerously In Love"}
M = json.loads(open("morceaux.js", encoding="utf-8").read().split("=", 1)[1].strip().rstrip(";"))
k = lambda s: "".join(c for c in s.lower() if c.isalnum())
BAD = ("live", "remix", "karaoke", "instrumental", "acoustic", "demo", "unplugged", "edit", "mix)")
def f(m):
    alb = P.get(m["titre"])
    if not alb: return
    u = "https://itunes.apple.com/search?" + urllib.parse.urlencode(dict(term=f'{m["titre"]} {m["artiste"].split(" & ")[0]} {alb}', entity="song", limit=50, country="fr"))
    try: r = json.load(urllib.request.urlopen(u, timeout=20))["results"]
    except Exception as e: return f'ECHEC {m["titre"]} {e}'
    ok = [x for x in r if x.get("previewUrl") and k(alb) in k(x["collectionName"]) and k(m["titre"])[:10] in k(x["trackName"]) and k(m["artiste"])[:4] in k(x["artistName"]) and not any(b in x["trackName"].lower() for b in BAD)]
    if not ok: return f'GARDE {m["titre"]}'
    x = min(ok, key=lambda x: len(x["trackName"]) + len(x["collectionName"]))
    m["son"], m["image"] = x["previewUrl"], x["artworkUrl100"].replace("100x100", "600x600")
    return f'{x["trackName"]} | {x["artistName"]} | {x["collectionName"]}'
with ThreadPoolExecutor(4) as e: [print(r) for r in e.map(f, M) if r]
open("morceaux.js", "w", encoding="utf-8").write("window.MORCEAUX = " + json.dumps(M, ensure_ascii=False, indent=1) + ";\n")
