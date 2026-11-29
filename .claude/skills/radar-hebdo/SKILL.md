---
name: radar-hebdo
description: Complète le Radar recettes de CookWithBash (viraux sourcés, formats, focus, saison, classiques, astuces, calendrier) : chaque jour on ajoute à la semaine en cours sans rien effacer, le lundi on ouvre la semaine. À utiliser quand Ilyes demande « fais le radar », « complète le radar », « mets à jour mon calendrier », ou par la tâche quotidienne de 9 h 52.
---

# Radar quotidien

Objectif : compléter le document de la semaine en cours (`radar-recettes/data/semaines/AAAA-Wnn.json` et le même document dans la collection `radar` de la page), chaque jour un peu plus, et tenir le calendrier. Règle d'Ilyes : « ne te limite pas, complète de plus en plus » : on n'enlève jamais une entrée, on ajoute tout ce qui a un chiffre relevé et une version possible pour lui. Lire `radar-recettes/README.md` une fois pour la structure.

## Étapes

1. **La semaine en cours** : lire le document `radar/<AAAA-Wnn>` de la page (ArtifactData, action get ; `python3 radar-recettes/scripts/semaine.py id` donne l'identifiant). S'il n'existe pas (lundi), `python3 radar-recettes/scripts/semaine.py new` crée le squelette. On complète toujours l'existant, on n'écrase jamais.
2. **Relire la semaine précédente** (fichier précédent dans `data/semaines/`, ou la base) pour ne pas reproposer les mêmes vidéos ni les mêmes « focus » ; relire la collection `statuts` (ses « non », ses « à faire » priorité 1).
3. **Ses enregistrements** (une fois par mois, ou si Ilyes le demande) : lire ses collections Instagram et TikTok (adresses dans le README, section « Les enregistrements d'Ilyes ») avec Chrome, en lecture seule, et marquer `e: true` / l'étiquette « dans tes enregistrements » sur les lignes de catalogue qu'il a lui-même mises de côté.
4. **Viraux (sans limite : tout ce qui est solide, souvent 15 à 30)** : chercher les vidéos food qui ont percé ces 14 derniers jours, France d'abord, puis Europe et monde. Sources par ordre : la liste virale du lundi (https://claude.ai/artifact/DQXpBfbUh6DLe7yNoMmVaF, à lire avec l'outil Artifact si la session l'a) ; vidIQ (`instagram_tiktok_outlier_search`, `outliers`) s'il y a des crédits ; sinon recherche web datée, et le dire dans `note`. Pour chaque vidéo : compte, plateforme, multiplicateur si connu, vues affichées, date de publication, lien https direct, pourquoi ça marche (mécanique d'ouverture, promesse), et « ta version » concrète pour CookWithBash (angle algérien ou halal, hook en une phrase à la voix d'Ilyes). Pas de vidéo sans chiffre relevé. Ilyes veut du volume : ne pas écrémer pour faire court, écrémer seulement ce qui n’a pas de chiffre ou pas de version possible pour lui.
5. **Formats (autant qu’il y en a de réels)** : mécaniques indépendantes du plat qui montent (ouverture sur le plat fini, série numérotée, roundup, son brut, « arrête d'acheter »…), avec la source.
6. **Focus (autant que la semaine en mérite, 6 à 12)** = ce qu'il doit tourner cette semaine, en croisant : un ou deux viraux adaptables ; la saison (`data/catalogues/saison.json`, `dates.json` : Avent, Noël, galette 3-6 janv., Yennayer 12 janv., Chandeleur 2 févr., Ramadan 8 févr.-9 mars 2027, Aïd el-Fitr 9-10 mars, Pâques 28 mars) ; un classique « libre » de `classiques.json` ; une astuce de la saison dans `astuces.json`. Respecter la cadence : un classique mijoté de saison + une nouveauté. Jamais un classique « bloqué » ni une recette publiée depuis moins de 24 mois.
7. **Vérifier** : `python3 radar-recettes/scripts/semaine.py check radar-recettes/data/semaines/<id>.json` doit passer.
8. **Reconstruire** : `python3 radar-recettes/scripts/build_page.py`.
9. **Publier** : écrire le document complété dans la base de la page (ArtifactData, url https://claude.ai/artifact/ByEUqfxkt9FGEdzhYZo7ku, collection `radar`, doc_id = identifiant de la semaine, `if_version` = la version lue à l'étape 1), vérifier par un get. La page n'a besoin d'être republiée (Artifact, même url, `dist/radar-recettes.html`, sans `capabilities` ni `icon`) que si un catalogue a changé. Commit + push sur `main` du fichier de semaine et de ce qui a changé.
10. **Calendrier** : exporter la collection `statuts` de la page (ArtifactData, action `list`, `out_dir`), lancer `python3 radar-recettes/scripts/calendrier.py <dossier>` puis commit + push de `radar-recettes/dist/a-tourner.ics` sur `main` : c'est le fichier que lit l'abonnement Apple Calendrier d'Ilyes. Les lignes « À faire » sans jour ne s'y trouvent pas : les lui rappeler dans le bilan.
11. **Bilan en 8 lignes** : la vidéo la plus instructive et sa version CookWithBash, les 2 ou 3 focus avec leur hook, l'astuce de la semaine, ce qui n'a pas pu être relevé.

## Garde-fous

- Catalogues (`saison.json`, `classiques.json`, `astuces.json`, `dates.json`) : les mettre à jour quand Ilyes publie une recette (champ `fait` d'un classique, passage de « libre » à « bloqué ») ou quand une date approche ; une modification de catalogue demande un `build_page.py` et une republication de la page.
- Ne jamais inventer de vues, de date ou de compte. Une vidéo dont on n'a lu que la légende est signalée comme telle.
- Les statuts cochés par Ilyes sur la page (collection `statuts` de la base) priment : ne pas reproposer un « pas pour moi » ; un « À faire » priorité 1 sans jour fixé est le premier focus de la semaine ; un « Tourné, à publier » est à rappeler dans le bilan tant qu'il n'a pas de jour.
- Quand une recette de `tournes.json` ou de `reposts.json` sort (vue sur son profil), la déplacer dans `publies_recemment` / mettre à jour `passages` et `verdict`, puis `build_page.py` et republier.
