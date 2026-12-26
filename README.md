# Le jeu musical

Un blind test entre potes : la pochette est pixelisée, le son est sous l'eau, et les deux deviennent clairs en 30 secondes.

## Lancer

Il faut Python et une connexion internet (pochettes et extraits viennent du catalogue Apple).

```
git clone https://github.com/alliancegauches-gif/le-jeu-musical.git
cd le-jeu-musical
python -m http.server 8791 --bind 127.0.0.1
```

- Prototype jouable : http://127.0.0.1:8791/prototype/
- Maquettes : http://127.0.0.1:8791/maquettes/project/Main.dc.html

## Reprendre avec Claude

Ouvrir le dossier dans Claude Code : il lit `CLAUDE.md` tout seul. Premier message possible : « Lis CLAUDE.md et pitch.md, lance le prototype, puis dis-moi où on en est. »
