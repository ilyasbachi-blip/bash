# Radar recettes

Veille de CookWithBash, complétée chaque jour : ce qui a percé sur les réseaux, ce que la saison appelle, les classiques toujours recherchés, les astuces du moment, et ce qu'Ilyes a décidé de tourner. Une page HTML, une semaine = un fichier qui grossit du lundi au dimanche (on n'y enlève jamais rien).

## Arborescence

```
radar-recettes/
  page/template.html          la page, avec des emplacements __SAISON__, __DATES__, __CLASSIQUES__, __ASTUCES__, __SEMAINES__
  data/catalogues/            saison.json, dates.json, classiques.json, astuces.json, reposts.json (sa liste de reposts passée à la règle), tournes.json (ce qui est déjà tourné : projets CapCut du Mac)
  data/semaines/AAAA-Wnn.json une semaine = un fichier (semaine ISO, lundi = start)
  scripts/semaine.py          id | new | check  (identifiant ISO, squelette, vérification de structure)
  scripts/build_page.py       assemble dist/radar-recettes.html à partir du template, des catalogues et des semaines
  scripts/calendrier.py       construit dist/a-tourner.ics (calendrier Apple) à partir d'un export de la collection statuts
  dist/radar-recettes.html    la page construite (à republier sur claude.ai)
  dist/a-tourner.ics          le calendrier des tournages « À faire » avec un jour (abonnement Apple Calendrier)
  refais/                     la page « Je refais ou pas » (template.html, data.py = les 46 idées de fin d'année, build.py → dist/je-refais-ou-pas.html)
  analyse/                    scripts d'analyse des comptes (Instagram, TikTok, YouTube) ; leurs données restent hors git
```

## Comment la page lit ses données

La page publiée (https://claude.ai/artifact/ByEUqfxkt9FGEdzhYZo7ku) déclare les capacités `db` et `user` :

- collection `radar` : un document par semaine, mêmes champs que les fichiers de `data/semaines/`. Quand la base répond, elle remplace les semaines embarquées dans la page.
- collection `statuts` : les choix d'Ilyes, un doc par ligne : `id`, `st` (`todo` à faire / `tourne` tourné, à publier / `fait` publié / `non` / vide), `prio` (`1` cette semaine, `2` bientôt, `3` plus tard, vide), `date` (jour de tournage AAAA-MM-JJ ou vide), `t` (titre), `o` (origine), `url`, `moi`, `ts`. L'onglet « À tourner » de la page les regroupe par priorité puis par date.

Les semaines embarquées par `build_page.py` sont donc un secours (page lisible même sans base) et une sauvegarde versionnée. Pour qu'une nouvelle semaine apparaisse sur la page publiée sans republier, écrire le document dans la collection `radar` (outil `ArtifactData` côté claude.ai, ou la tâche planifiée « Radar recettes du lundi », 9 h 52 Paris).

## Structure d'une semaine

```json
{
  "start": "2026-11-23", "label": "Semaine du 23 novembre 2026", "releve": "25 novembre 2026",
  "note": "sources et limites du relevé",
  "viral":   [{"id": "cesar-bocal", "t": "…", "src": "@compte · plateforme (multiplicateur)", "vues": "11,4 M", "date": "20 oct.", "tags": ["sauce"], "meca": "pourquoi ça marche", "moi": "ta version", "url": "https://…"}],
  "formats": [{"t": "…", "src": "…", "d": "…"}],
  "focus":   [{"t": "…", "q": "quand", "d": "pourquoi"}]
}
```

Identifiants de ligne utilisés par les statuts : `v:<id>` pour un viral, `f:<semaine>:<index>` pour un focus, `s:<mois>:<index>` saison, `c:<titre>` classique, `a:<hiver|ete|bases|frigo>:<index>` astuce, `r:<titre>` repost, `b:<montee|rushes>:<index>` ligne « Dans la boîte ».

## Ce qui est déjà tourné (`tournes.json`)

Relevé des projets CapCut du Mac d'Ilyes (`~/Movies/CapCut/User Data/Projects/com.lveditor.draft`, lecture seule, via le Mac lié), croisé avec l'historique de publication : une timeline de 60 à 140 s = montage fini ; plusieurs minutes = rushes ou dérush. `montee` (prêtes à publier), `rushes` (à monter), `publies_recemment`, `epingles` (Instagram et TikTok). À refaire quand Ilyes le demande (« regarde mon cloud ») ou une fois par mois : les dates viennent de `draft_info.json` (tm_draft_modified) de chaque projet.

## Reposts (`reposts.json`)

Sa liste, une entrée par recette : `t`, `orig`, `passages` (dates et vues relevées), `verdict` (`ok`, `tiktok` = repost TikTok seulement, `angle` = seulement avec un angle neuf, `attendre`, `mesurer`, `non`), `q` (quand), `r` (coin du monde), `a` (ce que ça donne). Le verdict applique la règle des 24 mois et des trois années d'affilée ; il se met à jour quand une recette sort.

## Page « Je refais ou pas » (`refais/`)

Page à part (https://claude.ai/artifact/WwsUZEetQF3K5XhqsvER6p, capacités `db` et `user`) : les 46 idées virales de fin d'année 2026 (doc du projet « Recettes virales fin d'année »), groupes A–H, et un formulaire « Je suis tombé sur un truc » pour ses propres trouvailles. Ses choix vont dans la collection `decisions` de cette page, un doc par ligne, **mêmes champs que `statuts`** (`id`, `st` = `todo`/`non`/vide, `prio`, `date`, `t`, `o`, `url`, `moi`, `ts`, plus `perso: true` pour une trouvaille, id `moi:<horodatage>`). Les ids des idées sont ceux du Radar quand la ligne y existe (`v:etoile-camembert`, `b:rushes:9`, `r:La3dess (soupe de lentilles)`…), sinon `fa:<n>`.

Pour que ces choix arrivent dans l'onglet « À tourner » du Radar et dans le calendrier : exporter `decisions` (ArtifactData, action `list`, `out_dir`, url de cette page), puis pour chaque doc dont le `ts` est plus récent que le doc `statuts` de même id (ou absent), l'écrire tel quel dans `statuts` du Radar (ArtifactData `set`, même id). `calendrier.py` accepte aussi directement un dossier qui contient les deux exports (le plus récent `ts` gagne). Reconstruction de la page : `python3 refais/build.py`, puis republier `dist/je-refais-ou-pas.html` sur la même url (sans `capabilities` ni `icon`).

## Calendrier Apple

Les lignes « À faire » qui ont un jour de tournage deviennent des événements « journée entière » dans `dist/a-tourner.ics`, lu par Apple Calendrier en abonnement à l'adresse https://raw.githubusercontent.com/ilyasbachi-blip/bash/main/radar-recettes/dist/a-tourner.ics (iPhone : Réglages → Apps → Calendrier → Comptes → Ajouter un compte → Autre → « Ajouter un cal. avec abonnement » ; Mac : Fichier → Nouvel abonnement à un calendrier). Le fichier n'est pas mis à jour en direct : il faut

1. exporter la collection `statuts` du Radar et la collection `decisions` de la page « Je refais ou pas » (ArtifactData, action `list`, `out_dir`, dans le même dossier),
2. `python3 scripts/calendrier.py <dossier de l'export>`,
3. commit + push de `dist/a-tourner.ics` sur `main`.

Ce qui y figure (titre du plat, priorité, jour) est public comme le reste du dépôt : pas de chiffre, pas de donnée de compte.

## Cycle quotidien

La tâche planifiée « Radar recettes quotidien » (9 h 52 Paris, tous les jours) suit la skill `radar-hebdo` : lundi elle ouvre la semaine, chaque jour elle complète la même semaine (viraux, formats, focus), met à jour les catalogues si besoin, régénère le calendrier et pousse sur `main`. À la main :

1. `python3 scripts/semaine.py new` le lundi, puis compléter le fichier de la semaine en cours les autres jours (ou lancer la skill `radar-hebdo`).
2. `python3 scripts/semaine.py check data/semaines/<id>.json`
3. `python3 scripts/build_page.py`
4. Écrire la semaine dans la base de la page (ArtifactData) ou republier `dist/radar-recettes.html` sur la même url.
5. Regénérer le calendrier (section ci-dessous) si des statuts ont changé.

## Catalogues

- `saison.json` : par mois (`"11"`, `"12"`, `"1"`, `"2"`…), titre, plats `[nom, pourquoi]`, produits. Ajouter les mois manquants au fil de l'année.
- `dates.json` : `[date, quoi, la vidéo]`.
- `classiques.json` : `t`, `fait` (dernière publication connue), `ok` (libre = jamais fait ou plus de 24 mois), `q` (quand), `a` (angle), `r` (coin du monde : `maghreb`, `afrique`, `orient`, `asie`, `france`, `europe`, `ameriques` ; la page filtre dessus), `e` (true = Ilyes l'a lui-même enregistré sur Instagram ou TikTok).

## Les enregistrements d'Ilyes (source à relire chaque mois)

Ce qu'il enregistre dit ce qu'il a envie de tourner. À lire avec Chrome, connecté à ses comptes, en lecture seule :

- Instagram : https://www.instagram.com/cookwithbash/saved/ — collections « Recette » (×2, ~160 posts), « Recettes » (×2), « Bricks », « Soupe », « A faire » (restaurants), « Algérie » (voyage), et « Toutes les publications » pour les plus récents.
- TikTok : profil @cookwithbash, onglet Favoris (2 286 vidéos, 39 collections) — « Recette à faire 🍽️ » (42), « Recette ramadan » (66), « Brick » (15), « Recettes hiver 🥶 » (ail fermenté au miel), « Juice », « Huile d'olive », « Restaurant » (31).

Relevé du 26 novembre 2026 : les thèmes qui reviennent sont la charcuterie maison (magret séché, cachir, cervelas halal, bologna de poulet, saucisse maison), le « mieux fait maison » (bouillon concentré ×3, mayonnaise ×3, harissa, feuilles de brick, paneer, labneh, yaourt), la joue de bœuf (×3), les séries numérotées (« épisode 1 : Mexique », « Ramadan from around the world », « Mieux fait maison ép. 21 », « Fléchette & Fourchette », « day 4/30 »), les pommes de terre (roast potatoes ×4, mille-feuille, accordéon, maakouda ×3), les laitages orientaux (sütlaç, kazandibi, mouhalabié), l'Afrique de l'Ouest (dibi ×3, jollof ×2, thiakry ×2, attiéké, bissap) et la prep Ramadan en lots congelés. Les catalogues portent l'étiquette « dans tes enregistrements » sur les lignes concernées.
- `astuces.json` : `hiver`, `ete`, `bases` (épices et mélanges), `frigo` (bases du frigo et du congélateur), `[titre, détail, étiquette facultative]`. La page bascule sur été de mai à septembre.
- Une ligne cochée « Pas pour moi » disparaît de la page (le filtre « Pas pour moi » la montre à nouveau) ; elle reste dans le catalogue, la skill ne la repropose pas.

## Analyse des comptes (`analyse/`)

`build_db.py` construit la base « une ligne par publication et par plateforme » à partir de relevés bruts (Instagram Insights, TikTok Studio, YouTube Studio) placés dans `analyse/data/` : `ig_media_180d.tsv`, `ig_titles.tsv`, `ig_insights_raw.tsv`, `ig_insights_compact.txt`, `tiktok_all.psv`, `tiktok_detail.psv`, `yt_shorts.tsv`, `yt_videos.tsv`. `make_csv.py` prépare l'import Google Sheets. Ces données sont privées : `analyse/data/` et `analyse/out/` sont ignorés par git. La base vivante est le Google Sheet « CookWithBash — Base publications & suivi éditorial ».
