# Cherche chaque tube dans le catalogue Apple et ecrit morceaux.js
import json, time, urllib.parse, urllib.request
L = """1975|Bohemian Rhapsody|Queen
1976|Dancing Queen|ABBA
1977|Stayin' Alive|Bee Gees
1979|Another Brick in the Wall|Pink Floyd
1980|Back In Black|AC/DC
1982|Africa|Toto
1983|Billie Jean|Michael Jackson
1983|Sweet Dreams (Are Made of This)|Eurythmics
1985|Take On Me|a-ha
1987|Never Gonna Give You Up|Rick Astley
1991|Smells Like Teen Spirit|Nirvana
1995|Gangsta's Paradise|Coolio
1996|Wannabe|Spice Girls
1998|...Baby One More Time|Britney Spears
2000|One More Time|Daft Punk
2002|Lose Yourself|Eminem
2003|Seven Nation Army|The White Stripes
2003|Crazy In Love|Beyonc
2006|Hips Don't Lie|Shakira
2009|Poker Face|Lady Gaga
2010|Alors on danse|Stromae
2011|Rolling in the Deep|Adele
2012|Gangnam Style|PSY
2013|Papaoutai|Stromae
2014|Uptown Funk|Mark Ronson
2017|Shape of You|Ed Sheeran
2019|Blinding Lights|The Weeknd
2021|abcdefu|GAYLE
2023|Flowers|Miley Cyrus
2024|Espresso|Sabrina Carpenter"""
BAD = ("live", "remix", "karaoke", "cover", "instrumental", "acoustic", "demo", "mix)", "edit", "sped")
out = []
for l in L.split("\n"):
    y, t, a = l.split("|")
    u = "https://itunes.apple.com/search?" + urllib.parse.urlencode(dict(term=t + " " + a, entity="song", limit=25, country="fr"))
    try: r = json.load(urllib.request.urlopen(u, timeout=20))["results"]
    except Exception as e: print("ECHEC", t, e); time.sleep(4); continue
    k = lambda s: "".join(c for c in s.lower() if c.isalnum())
    ok = [x for x in r if x.get("previewUrl") and a.lower() in x["artistName"].lower() and k(t)[:12] in k(x["trackName"])]
    ok.sort(key=lambda x: (any(b in (x["trackName"] + x["collectionName"]).lower() for b in BAD), len(x["trackName"])))
    if not ok: print("ABSENT", t); time.sleep(3.2); continue
    x = ok[0]
    out.append(dict(annee=int(y), titre=t, artiste=x["artistName"], son=x["previewUrl"], image=x["artworkUrl100"].replace("100x100", "600x600")))
    print(y, "|", x["trackName"], "|", x["artistName"], "|", x["collectionName"])
    time.sleep(3.2)
open("morceaux.js", "w", encoding="utf-8").write("window.MORCEAUX = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
print(len(out), "morceaux")
