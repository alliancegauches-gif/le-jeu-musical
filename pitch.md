# Le jeu musical : le pitch remis en ordre

26 décembre 2026. Maquettes : https://claude.ai/artifact/Rk6AbXTM9HjkFk1hoEzvik (sources dans `maquettes/project`).
Prototype jouable avec 29 tubes connus : `prototype/index.html` (liste dans `prototype/morceaux.js`). Tout le monde y joue sur le même écran.

## L'idée

Un blind test entre potes, en vocal. La pochette est pixelisée et le son est sous l'eau ; les deux deviennent clairs en 30 secondes. Les morceaux viennent des tops de l'année des joueurs.

## Ce que vous avez décidé

- On arrive, on met son pseudo, on commence. On peut inviter des potes ou jouer seul.
- L'image se précise par paliers de 2 à 3 secondes.
- Le son part étouffé et s'éclaircit. Les paroles n'arrivent que dans les 5 à 10 dernières secondes.
- Entre amis : on buzze, on dit la réponse à voix haute, on s'attribue le point ou non.
- En solo : on choisit la réponse dans une liste et l'ordinateur juge.
- Personne ne trouve : on passe au morceau suivant.
- Save One Music sert d'inspiration ; les morceaux viennent d'abord des joueurs.

## Ce que je propose (à corriger)

- **30 secondes** par morceau, voix à partir de la 22e. 15 secondes en option.
- **Celui qui buzze voit seul la réponse.** S'il s'est trompé, le morceau repart et les autres peuvent encore jouer.
- **Un top 5 par joueur**, recopié depuis son récap de l'année (Wrapped, Replay...), avec une recherche.
- **À la fin du morceau, on découvre de quel top il vient.**
- **Deux sources de morceaux** : « Nos morceaux », et « Année par année » avec le plus voté de chaque année.

## Ce que j'ai vérifié

| Sujet | Constat |
|---|---|
| Spotify | Une appli personnelle est limitée à son propriétaire et 5 autres personnes. Le règlement interdit de créer un jeu, « including trivia quizzes ». |
| Deezer | La création de nouvelles applis est fermée, d'après plusieurs développeurs. Une fermeture de l'accès public en janvier 2027 est annoncée par des tiers, pas confirmée par Deezer. |
| SoundCloud | Il faut un abonnement Artist Pro pour obtenir un accès. |
| Apple (recherche iTunes) | Donne pochettes et extraits sans compte, lisibles et filtrables dans un navigateur (testé sur un morceau). Environ 20 recherches par minute. Les conditions réservent ces extraits à la promotion, pas au divertissement. |
| Save One Music | Le jeu d'origine est sur saveonegame.com/music. Un site de fans, saveonemusic.org, publie le morceau le plus voté par année, de 1970 à 2025. Conditions de réutilisation non lues. |

## Ce qui reste ouvert

1. **Les droits.** Un essai entre amis et un site public ne posent pas la même question : aucune des sources ci-dessus n'autorise clairement un quiz public.
2. **Enlever la voix.** Les extraits sont déjà mixés. Dans le navigateur, on peut atténuer la voix, avec un résultat inégal selon les morceaux. L'enlever proprement demande de préparer chaque morceau à l'avance. Pas encore testé.
3. **Le propriétaire du morceau.** Il le reconnaît tout de suite. Il peut passer son tour, ou jouer quand même.
4. **Les points.** Un point par morceau, ou plus si on trouve vite ?

## Sources

- https://developer.spotify.com/policy (version datée du 7 janvier 2027)
- https://developer.spotify.com/documentation/web-api/concepts/access-tiers
- https://github.com/murdos/musicbrainz-userscripts/issues/1195
- https://developers.soundcloud.com/docs/api/register-app
- https://performance-partners.apple.com/search-api
- https://saveonemusic.org/from-each-year/
