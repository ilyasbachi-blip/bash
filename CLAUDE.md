# CookWithBash — dépôt de travail

Dépôt d'Ilyes Bachi (CookWithBash) : créateur culinaire français, cuisine algérienne, recettes du monde, street food, voyages ; auteur de « Saveurs d'Algérie » (Solar, 2026). Public francophone. Réponds en français, tutoiement, phrases courtes.

## Règles qui s'appliquent à tout ce qui sort d'ici

- Halal strict, sans alcool : exclure ou remplacer alcool, porc, gélatine animale non halal. Toujours « ma version de », jamais de logo ni de marque nommée.
- Jamais publier, liker, commenter ou envoyer quoi que ce soit au nom d'Ilyes. Ce dépôt prépare ; Ilyes publie.
- Chiffres : uniquement relevés et datés (vues telles qu'affichées, date du relevé, source). Jamais d'estimation, jamais un total de hashtag.
- Re-tournages : jamais à l'identique avant 24 mois, jamais une troisième année d'affilée pour la même recette (perte moyenne observée −63 %).
- Cadence éditoriale : 2 recettes par semaine minimum, un classique mijoté de saison + une nouveauté.
- Titres : « La recette de … » avec le nom exact du plat. Vidéos TikTok de 1:05 à 1:15 minimum, jamais pile 1:00. Légendes sans puces, 5 hashtags maximum.
- Hooks dans la voix d'Ilyes : simple, chaleureux, « vous », une phrase.
- Données privées (statistiques détaillées des comptes, revenus) : jamais dans ce dépôt public. Les relevés bruts vont dans des dossiers ignorés par git (`radar-recettes/analyse/data/`, `radar-recettes/analyse/out/`).

## Contenu

- `radar-recettes/` : la veille hebdomadaire (page HTML, données par semaine, catalogues saison / classiques / astuces, scripts). Lire `radar-recettes/README.md` avant d'y toucher. La procédure (quotidienne : compléter la semaine en cours sans rien effacer ; le lundi : ouvrir la semaine) est la skill `radar-hebdo` (`.claude/skills/radar-hebdo/SKILL.md`), exécutée par la tâche planifiée « Radar recettes quotidien » à 9 h 52.

## Où vivent les autres pièces (côté claude.ai, pas dans ce dépôt)

- Page Radar publiée : https://claude.ai/artifact/ByEUqfxkt9FGEdzhYZo7ku (sa base contient les semaines et les statuts cochés par Ilyes : À faire + priorité + jour de tournage).
- Calendrier des tournages (abonnement Apple Calendrier) : `radar-recettes/dist/a-tourner.ics`, régénéré par `radar-recettes/scripts/calendrier.py` depuis les statuts ; quand Ilyes dit « mets à jour mon calendrier », c'est cette procédure (README du radar).
- Page « Je refais ou pas » (46 idées virales de fin d'année + ses trouvailles, décisions dans sa collection `decisions`, recopiées dans les `statuts` du Radar à chaque passage) : https://claude.ai/artifact/WwsUZEetQF3K5XhqsvER6p — source dans `radar-recettes/refais/`.
- Liste virale du lundi : https://claude.ai/artifact/DQXpBfbUh6DLe7yNoMmVaF
- Banque d'idées : https://claude.ai/artifact/XYhgKE3jiWiyYbTeHkD2zm
- Base publications & suivi éditorial (Google Sheet) : https://docs.google.com/spreadsheets/d/11Zy8prS_eFCba4k7-R41zxKK0LurBrQuFRrIiOxPRSI/edit
