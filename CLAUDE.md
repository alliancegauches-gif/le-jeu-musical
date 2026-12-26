# Le jeu musical : guide de reprise

Lire `pitch.md` d'abord : l'idée, ce qui est décidé, ce qui est seulement proposé, ce qui reste ouvert, les sources.

## Où en est le projet (26 décembre 2026)

Phase de conception. Un prototype jouable existe ; il sert à essayer le jeu, pas de base technique définitive. La question des droits et de l'accès aux comptes de streaming est mise de côté pour l'instant, à la demande du porteur du projet : on continue à concevoir.

## Les fichiers

- `prototype/index.html` : tout le jeu, HTML, CSS et JavaScript sans dépendance ni compilation.
- `prototype/morceaux.js` : les 29 tubes (titre, artiste, année, adresses de l'extrait et de la pochette chez Apple). Aucun son ni image n'est stocké ici.
- `prototype/chercher-morceaux.py` : recrée `morceaux.js` de zéro ; `corriger-pochettes.py` remet ensuite les pochettes d'origine. Stayin' Alive et Bad Romance ont été corrigés à la main : relancer les scripts perd ces deux corrections.
- `maquettes/project/*.dc.html` : maquettes au format Claude Design, avec morceaux inventés. `support.js` est un petit moteur local pour les ouvrir dans un navigateur.

Lancer : voir `README.md`.

## Comment marche une manche

- Durée 30 s (ou 15). Dix paliers d'image, tableau `PALIERS`.
- Son : un filtre passe-bas s'ouvre pendant les trois premiers quarts. Jusqu'à 22/30 on joue `sansVoix` (ce qui n'est pas au centre du mixage, plus la basse), ensuite `clair` (l'extrait tel quel). Voir `brancher()` et `regler()`.
- Phases dans `P.phase` : charge, joue, qui, dit, verifie (à plusieurs), ecrit (en solo), fini, panne. L'affichage est dans `zone()`.
- La recherche d'autres morceaux passe par une balise script, car le catalogue Apple refuse `fetch` ; ses extraits et pochettes, eux, l'acceptent.

## Ce qui manque ou reste à juger

- Jeu à distance : code, QR code, un écran par joueur. Aujourd'hui tout le monde joue sur le même écran, donc « Voir la réponse » la montre à tous.
- Atténuation de la voix : jamais jugée à l'oreille.
- Certaines pochettes portent le titre, lisible avant la fin (Gangnam Style).
- « Mon top 5 » ne contient que les morceaux du premier joueur.

## Règles

- Tout en français, tutoiement dans le jeu, phrases courtes. Aucune explication technique à l'écran.
- Style : fond bleu pâle, encre bleu nuit, orange réservé au buzzer et aux actions principales. Le jeu doit rester jouable au téléphone.
- Ne pas présenter une proposition comme une décision du porteur.
