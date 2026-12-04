# -*- coding: utf-8 -*-
"""Les 48 idées « fin d'année » (doc du 2–3 déc. 2026) pour la page « Je refais ou pas »
(https://claude.ai/artifact/WwsUZEetQF3K5XhqsvER6p). Construction : python3 refais/build.py → dist/je-refais-ou-pas.html,
puis republication de la page avec l'outil Artifact (url ci-dessus, sans capabilities ni icon).
Champs : n, g (groupe), id (identifiant partagé avec le Radar : v:<viral>, b:rushes:<i>, r:<repost>, fa:<n>),
t, src, vues, date, url, d (ce que c'est), moi (ta version), when (timing), boite (vrai = rushes à monter).
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W49 = json.loads((ROOT / "data/semaines/2026-W49.json").read_text(encoding="utf-8"))
URL = {v["id"]: v.get("url", "") for v in W49["viral"]}

GROUPS = [
    ("A", "Fromage fondu", "Le terrain où tout explose : camembert, brie, raclette, reblochon. Le plan qui compte : le fromage qui coule."),
    ("B", "Soupe et pain au fromage", "La machine @alenakhmil : une soupe, et à la fin le pain au fromage qui trempe."),
    ("C", "Viandes de fête et plats de fou", "Souris d'agneau, Wellington, agneau des steppes : le réveillon et le plat géant."),
    ("D", "Pommes de terre", "La valeur sûre, en version algérienne."),
    ("E", "Pains farcis et street food", "Ton terrain : pain farci, naan, kebab, tenders."),
    ("F", "Desserts de Noël", "Simples, en forme d'étoile ou de sapin, et ça part."),
    ("G", "Formats « idée de fou »", "Indépendants du plat : un format, et n'importe quelle recette dedans."),
    ("H", "Déjà dans la boîte", "Des rushes qui ont déjà leur preuve de marché. Ici le choix, c'est « je monte » ou pas."),
]

REF = {"b:rushes:34": "kebab-ammey", "b:rushes:9": "tenders-loulou", "b:rushes:17": "kefta-frites-loulou", "b:rushes:1": "pain-farci-14M", "b:rushes:24": "naan-fromage"}
I = []
def add(n, g, id, t, src, vues, date, url, d, moi, when="", boite=False):
    if not url and id.startswith("v:"):
        url = URL.get(id[2:], "")
    if not url and id in REF:
        url = URL.get(REF[id], "")
    I.append(dict(n=n, g=g, id=id, t=t, src=src, vues=vues, date=date, url=url, d=d, moi=moi, when=when, boite=boite))

# A
add(1,"A","v:etoile-camembert","L'étoile feuilletée au camembert","@alenakhmil · Instagram","49,2 M","16 nov.","https://www.instagram.com/reel/DfzG6Kmsuxy/",
    "Deux pâtes feuilletées, un camembert au centre, confiture de figues, jambon cru, torsadée en étoile qu'on déchire à table. La vidéo food la plus vue de l'automne, toutes langues confondues.",
    "Le jambon cru remplacé par ta bresaola ou ton jambon de dinde du pilote charcuterie, confiture de dattes au lieu des figues. Hook : « L'étoile qu'on déchire à table, et le jambon dedans c'est le mien. »","À sortir entre le 10 et le 20 déc.")
add(2,"A","v:brie-roti-poire","Brie rôti au romarin, poire et « prosciutto »","@charlie.ma.vie · Instagram","14,8 M","1er nov.","https://www.instagram.com/reel/DfNJW10sDOo/",
    "Un brie entier au four, poire, miel, viande séchée dessus, pain à tremper.",
    "Brie rôti, poire, miel de thym, et ton magret séché (lancé début décembre, prêt vers le 20) ou la bresaola. Le plan : la cuillère qui s'enfonce.","21–27 déc.")
add(3,"A","v:pdt-camembert","Pommes de terre au camembert fondu","@alenakhmil · Instagram","8,9 M","19 oct.","https://www.instagram.com/reel/Deq0OrUBKA7/",
    "Grenailles bouillies, beurre ail-piment-thym, camembert entier fondu au centre du plat.",
    "« La raclette du pauvre » : grenailles + camembert + ton bacon de bœuf en lamelles, 20 minutes.")
add(4,"A","v:cocotte-montagnarde","La cocotte montagnarde","@helloandfood · Instagram","3,7 M","9 nov.","https://www.instagram.com/reel/DfhvCBgRI88/",
    "Pommes de terre, oignons, lardons, reblochon, tout dans une cocotte en fonte.",
    "Ton épisode 2 pour la cocotte, après la birria : lardons de bœuf fumé maison, reblochon. « La tartiflette qu'on n'avait pas le droit de manger. »","Décembre ou janvier.")
add(5,"A","v:welsh","Le Welsh","@seizemay · Instagram","3,3 M et 2,5 M","18 nov.","https://www.instagram.com/reel/Df5GwpQxklb/",
    "Pain, jambon, cheddar fondu à la bière, œuf. Deux vidéos le même jour.",
    "Cheddar fondu au bouillon et jus de pomme (sans bière), jambon de dinde maison, œuf au plat. « Le plat du Nord, version halal » : série plats français.")
add(6,"A","v:tete-de-moine-confiture","La tête de moine à la confiture","@not_so_superflu · Instagram","3,7 M","25 nov.","https://www.instagram.com/reel/DgLDEzmoMoC/",
    "La trend : les rosettes de fromage à la girolle avec de la confiture.",
    "Tête de moine + confiture de dattes ou de figues, en 30 secondes, pour la planche de Noël. Format astuce, zéro cuisson.")
add(7,"A","fa:7","La quiche façon tartiflette","@kinette_beautyfood · Instagram","2,6 M","26 nov.","https://www.instagram.com/reel/DgN1kWBxaE8/",
    "Lardons, reblochon, pommes de terre, dans une quiche.",
    "Lardons de bœuf, reblochon, pâte brisée maison « secouée dans une boîte » (4,6 M chez @helloandfood en octobre).")
add(8,"A","v:feuilletes-kinette","Mini feuilletés saumon-Boursin et sapins feuilletés","@kinette_beautyfood · Instagram","9,7 M · 4,7 M · 3,5 M · 2,7 M · 2,1 M","18 oct. → 29 nov.","https://www.instagram.com/reel/DepNJ4hxoty/",
    "Cinq vidéos, une formule : pâte feuilletée + saumon fumé + fromage frais + une forme de fête (sapin, couronne, étoile).",
    "Feuilletés au saumon fumé et labneh maison au za'atar ; et la version merguez-fromage pour ceux qui ne mangent pas de poisson. Deux vidéos, une journée de tournage.","7–13 déc.")
add(9,"A","v:couronne-noel-charlie","La couronne de Noël à partager pour l'apéro","@charlie.ma.vie · Instagram","4,3 M","16 nov.","",
    "Couronne feuilletée saumon fumé-fromage frais, à déchirer à plusieurs.",
    "Même famille : la couronne feuilletée au jambon de dinde maison.")
# B
add(10,"B","v:soupe-pain-fromage","La soupe et son pain à l'ail gratiné","@alenakhmil · Instagram","10,5 M · 9,9 M · 8,7 M · 2,9 M","13 oct. → 10 nov.","https://www.instagram.com/reel/DebfyvphmZJ/",
    "Tomate (10,5 M), velouté de potimarron entier rôti (9,9 M), poulet-légumes crémeuse (8,7 M), champignons (2,9 M). Toujours le même plan final : le pain au fromage trempé dans la soupe.",
    "Chorba frik + kesra à l'ail et au fromage grillée (le geste du livre, jamais la recette entière) ; velouté de potimarron au ras el hanout + pain à l'ail ; soupe à l'oignon sans vin + croûtons gratinés. Le pain qui trempe à la fin : non négociable.")
add(11,"B","r:La3dess (soupe de lentilles)","Le ragoût de lentilles « avec ce froid »","@charlie.ma.vie · Instagram","1,9 M","4 nov.","",
    "Le plat de lentilles d'hiver, filmé simple.",
    "La3dess en repost TikTok maintenant (re-tournage libre après le 8 mars 2027).")
add(12,"B","fa:12","Bœuf aux carottes et pommes de terre","@not_so_superflu 9,3 M · @louloukitchen_ 2,2 M · Instagram","9,3 M et 2,2 M","16 oct. et 6 nov.","",
    "Le mijoté le plus simple, deux fois au-dessus de 2 M.",
    "Tu l'as sorti le 25 novembre : rien à re-tourner, on relève à J+7 face à ces deux-là.","Déjà publié le 25 nov.")
# C
add(13,"C","v:souris-agneau-burak","La souris d'agneau servie à la main, sans un mot","@cznburak · Instagram","5,9 M","30 nov.","https://www.instagram.com/reel/DgXe6wRoigD/",
    "Burak sert une souris d'agneau géante à la main, sans un mot. Ses autres vidéos de la quinzaine : 35,7 M, 15,3 M, 10,9 M, 7,6 M.",
    "Souris d'agneau confite 7 heures, la viande qui glisse de l'os à la fourchette, servie à la main comme lui, pour le réveillon. Pas de phrase, le son brut.","15–23 déc.")
add(14,"C","v:lamb-syrne","« Lamb Syrne, welcome to Kazakhstan » et le beshbarmak","@vkadre_kz · @albert_cancook · Instagram","12,6 M et 4,2 M","5 et 11 oct.","https://www.instagram.com/reel/DeHX33HA2C1/",
    "L'agneau des steppes, bouilli entier avec les nouilles plates.",
    "« Un plat, un pays » : la rechta à l'agneau filmée comme un plat de steppe (la pâte étirée à la main, l'agneau entier), ou le kabuli pulao de ta liste.")
add(15,"C","fa:15","Le bœuf Wellington","@qistoh · @whoogys · @kennylsong · TikTok","196,7 K · 220 K · 168,1 K","2021 → 2026","",
    "Pas de million relevé, mais la recherche de Noël la plus constante, chaque année.",
    "Filet de bœuf, duxelles sans vin, crêpe, bresaola de bœuf à la place du jambon cru, pâte feuilletée au beurre : « le Wellington qu'on n'a jamais eu le droit de manger ».","Réveillon.")
add(16,"C","b:rushes:19","Entrecôte « Relais » : une viande, du beurre, une patate","@chef_theo_lignani · Instagram","2 M","23 oct.","",
    "Une entrecôte, un beurre, une pomme de terre : le plat de bistrot filmé serré.",
    "Tu as les rushes (« Entrecôte — dérush », 6 nov.) et le beurre aux herbes maison est ton idée. À monter.","",True)
# D
add(17,"D","v:nuggets-pommes-de-terre","Les nuggets de pommes de terre","@thezachchoi · TikTok · @courtneys_bites 2,6 M","9,5 M","23 nov.","",
    "La recette complète écrite à l'écran, croustillant en gros plan.",
    "La maakouda en nuggets, croustillante, trempée dans la harissa-mayo. Tu as trois montages de maakouda dans la boîte.","7–13 déc.")
add(18,"D","v:pdt-farcie-bechamel","Pommes de terre farcies bœuf-béchamel","@alenakhmil · Instagram","4,3 M","4 nov.","https://www.instagram.com/reel/DfU9Rr1sSvQ/",
    "La pomme de terre creusée, farcie, nappée, gratinée.",
    "La pomme de terre farcie à la kefta et béchamel : le goût du bourek dans une patate.")
add(19,"D","v:big-rosti-loulou","Le big rösti patate douce et la crème d'ail « dans tous mes plats »","@louloukitchen_ · Instagram","2,2 M et 2,8 M","16 et 10 nov.","",
    "Un rösti géant à la poêle, et la crème d'ail qu'elle met partout.",
    "La pâte d'ail et l'ail confit de tes astuces, en 30 secondes.")
add(20,"D","r:Parmentier au bœuf effiloché","Le hachis parmentier de cantine, en mieux","Libre depuis octobre (règle des 24 mois)","—","—","",
    "Le plat que tout le monde cherche en décembre sans le dire.",
    "Purée au beurre noisette, croûte au four, viande effilochée sans le dire. Titré « hachis parmentier ».")
# E
add(21,"E","v:pain-farci-14M","Le pain de pommes de terre farci au butter chicken","@kookmutsjes · Instagram","14,6 M","21 nov.","https://www.instagram.com/reel/DgATw8vMS9a/",
    "Il était à 3,2 M sur TikTok le 22 nov. : ×4,5 en dix jours.",
    "Batbout ou kesra farcie au poulet sauce tomate-crème, la coupe en premier plan. Tu as le butter chicken en rushes depuis le 6 nov. : c'est la même journée.","7–13 déc.")
add(22,"E","v:naan-fromage","Le naan au fromage","@ammey.food · Instagram","13,4 M et 3,1 M","30 et 28 oct.","https://www.instagram.com/reel/DfIDrNtIy1X/",
    "Naan au fromage à la poêle, et la version bœuf effiloché-raclette.",
    "Le matlouh au fromage à la poêle (tu as les rushes « Matlouh 2026 » du 8 nov.) et le cheese naan à la pâte d'ail.")
add(23,"E","b:rushes:34","Le kebab fait maison","@ammey.food · Instagram (et 1 M en Shorts)","4,7 M","4 nov.","",
    "Viande, pain, sauce : le kebab complet refait à la maison.",
    "Tu as 129 minutes de rushes de kebab complet depuis janvier : ton pilote fast-food peut sortir avant Noël.","",True)
add(24,"E","b:rushes:9","Les tenders croustillants sauce ail-herbes","@louloukitchen_ · Instagram","3,6 M","9 nov.","",
    "Tenders panés, sauce blanche à l'ail et aux herbes.",
    "Tu as les rushes « Tenders » (juil. 2025). À monter, avec la sauce blanche à l'ail maison.","3–6 déc.",True)
add(25,"E","b:rushes:17","Brochettes de kefta, frites maison, sauce blanche","@louloukitchen_ · Instagram","2 M","21 nov.","",
    "Le plateau kefta-frites-sauce, filmé d'en haut.",
    "Tu as « Brochette kefta — dérush » du 6 nov. À monter.","3–6 déc.",True)
add(26,"E","v:taguela-pain-sable","La taguela, le pain cuit dans le sable","@timessoukal · Instagram","9,6 M","16 nov.","",
    "Le pain touareg cuit dans le sable et la braise.",
    "La kesra sur le kanoun, ou le pain dans la braise chez ton boucher : « le pain de mes ancêtres, sans four ».")
add(27,"E","v:ramen-halal-hadri","Les ramens halal","@hadri.chef · Instagram","2,7 M","18 nov.","",
    "Le converti qui refait le plat qu'il aimait, en halal.",
    "Déjà dans tes classiques : ramen au bouillon de bœuf, œuf mariné, nouilles maison.")
add(28,"E","fa:28","Le cheesy beef burger","@alenakhmil · Instagram","2,6 M","2 nov.","",
    "Smash burger, fromage fondu, sauce maison.",
    "Smash burger au bacon de bœuf maison, sauce « secrète » maison.")
# F
add(29,"F","v:etoile-cookie","La mini étoile cookie","@les_recettes_de_joanna · Instagram","11,2 M","30 nov.","https://www.instagram.com/reel/DgXq7KWIf6U/",
    "11,2 M en 48 heures. Même compte : tarte étoile au chocolat 6,4 M, caramel fudge 2,3 M. La forme étoile + le chocolat + une recette en trois lignes.",
    "Étoiles de makrout aux dattes, ou cookies étoile fourrés à la pâte de dattes et noisettes. Goûter, cadeau, Noël.","21–27 déc.")
add(30,"F","v:nutella-noel","La cookie pie et les feuilletés de Noël à la pâte à tartiner","@fitwaffle 4 M · @alenakhmil 6 M · Instagram","4 M et 6 M","13 nov. et 2 déc.","https://www.instagram.com/reel/Dfr-htQRYQl/",
    "Les feuilletés d'@alenakhmil ont fait 6 M en 24 heures.",
    "« Ma version de » la pâte à tartiner, aux noisettes torréfiées, puis les sapins feuilletés avec.")
add(31,"F","v:cookie-crumble-loulou","Le cookie « pas le moral » et le mugcake cookie 3 minutes","@louloukitchen_ 3,9 M · @seizemay 3,2 M · Instagram","3,9 M et 3,2 M","12 et 13 nov.","",
    "Le cookie réconfort, en version poêle ou mug.",
    "Les cookies sont « jamais faits » dans ton catalogue : le cookie géant à la poêle, ou le mugcake.")
add(32,"F","fa:32","Le crumble du mercredi","@louloukitchen_ · Instagram","3,3 M","4 nov.","",
    "Le crumble du goûter, la cuillère qui casse la croûte.",
    "Crumble pommes-poires-cannelle, la cuillère qui casse la croûte.")
add(33,"F","v:pastilla-pommes","La pastilla aux pommes","@alenakhmil · Instagram","7,1 M","17 oct.","https://www.instagram.com/reel/DemKb9dMyqq/",
    "« Apple phyllo pie » : pâte filo, pommes, fromage frais, cannelle.",
    "Feuilles de brick, pommes, fleur d'oranger, amandes : la pastilla sucrée de Noël. Le pont Maghreb-fêtes le plus naturel de la liste.")
add(34,"F","fa:34","Pumpkin pie","@albert_cancook · Instagram","4,6 M","16 oct.","",
    "La tarte au potiron américaine.",
    "Tarte au potimarron aux épices (cannelle, gingembre, muscade), crème montée : Thanksgiving est passé, la tarte de décembre reste.")
# G
add(35,"G","v:quel-pays","« Quel pays a le meilleur… ? »","@jeremlecoach · Instagram","5,2 M et 3,5 M","23 et 11 nov.","",
    "Sept pays, sept drapeaux, un verdict (pain au chocolat, tacos).",
    "« Quel pays a le meilleur pain ? » (kesra, baguette, naan, pide, pita, msemen, injera) ; « le meilleur plat de pommes de terre » ; « le meilleur beignet » (sfenj, churros, donut).","28–31 déc.")
add(36,"G","fa:36","Le plat géant servi à la main, sans un mot","@cznburak · Instagram","35,7 M · 15,3 M · 10,9 M · 7,6 M","quinze jours","https://www.instagram.com/reel/DgXe6wRoigD/",
    "Invités célèbres et plats géants, zéro parole.",
    "Le plus grand bourek du monde (un mètre), la kesra géante, le cachir géant de ta banque d'idées. Une par mois.")
add(37,"G","v:serie-noel-ep1-dome","La série de Noël numérotée","@sandrinhacuisine · @casalitaaa · @aleratable · Instagram","2,4 M","24 nov.","",
    "« Série de Noël, épisode 1 », « J−45 avant Noël, épisode 1 » : la série numérotée fait revenir.",
    "« Mes 12 recettes de fêtes halal, épisode 1 » dès cette semaine : chaque recette de cette liste devient un épisode.")
add(38,"G","v:legende-un-mot","La légende d'un seul mot","@ireneykchoi · Instagram","6,7 M","28 oct.","",
    "« onion » : processus filmé serré, son brut, un mot en légende (et la César à 11,8 M).",
    "« ail. », « kesra. », « joue. » : à tester sur une recette que tu connais par cœur.")
add(39,"G","v:one-pot-flemme","« POV : t'as la flemme de faire la vaisselle »","@seizemay · Instagram","5,9 M","7 nov.","",
    "Un one-pot, texte à l'écran, zéro vaisselle.",
    "Le one-pot rechta, le one-pot tlitli : une casserole, zéro vaisselle, texte à l'écran.")
add(40,"G","v:trois-niveaux","« 3 niveaux » d'un même plat","@albert_cancook · Instagram","6,2 M","7 nov.","",
    "Trois niveaux de dîner en amoureux, du plus simple au plus fou.",
    "« 3 niveaux de couscous : étudiant, maman, chef » ; « 3 niveaux de chorba ».")
add(41,"G","v:vivre-en-algerie-24h","Le défi d'un pays tiré au sort","@fanny.scg · Instagram","1,5 M","17 nov.","",
    "« Vivre en Algérie 24 h » : un pays tiré au sort, une journée.",
    "« Un pays tiré au sort, je cuisine son plat national ce soir » : ta roue des pays.")
add(42,"G","fa:42","Le roundup : « mes 5 mijotés de l'hiver »","Format mesuré à 10 × la médiane cette semaine","—","—","",
    "Une vidéo qui rassemble cinq plats déjà tournés.",
    "Sans rien re-tourner, avec tes rushes : tes cinq mijotés, trente secondes chacun.")
# H
add(43,"H","b:rushes:1","Butter chicken (rushes du 6 nov.)","Preuve : le pain farci au butter chicken, 14,6 M chez @kookmutsjes","14,6 M","21 nov.","https://www.instagram.com/reel/DgATw8vMS9a/",
    "81 minutes dérushées, plus 2 h 27 de rushes de mars.",
    "À monter tel quel, ou à servir dans le pain farci (idée 21) : même journée.","",True)
add(44,"H","b:rushes:24","Matlouh 2026 (rushes du 8 nov.)","Preuve : le naan au fromage, 13,4 M chez @ammey.food","13,4 M","30 oct.","https://www.instagram.com/reel/DfIDrNtIy1X/",
    "23 minutes, jamais publié sur TikTok depuis 2023.",
    "Le matlouh au fromage à la poêle : le même geste que le naan, en algérien.","",True)
add(45,"H","b:rushes:4","Gratin dauphinois (rushes de mai 2025)","Preuve : le gratin dauphinois à 15,4 M chez @charlie.ma.vie","15,4 M","19 sept.","",
    "37 minutes, jamais publié.",
    "Le gratin de décembre, la croûte qui craque, « sans crème » ou « à la crème » : à monter.","",True)
add(46,"H","b:rushes:3","Mafé (rushes de mai 2025)","Ton pilier Afrique de l'Ouest","—","—","",
    "17 minutes, tourné depuis un an et demi, jamais publié.",
    "Le mafé de bœuf à la pâte d'arachide : à monter, c'est la nouveauté « monde » de janvier.","",True)

# Ajouts d'Ilyes (4 déc., 1 h 30) : relevé TikTok recherche + grille Instagram du 4 déc.
add(47,"E","fa:47","Le crispy kebab wrap","@charlie.ma.vie · Instagram (France)","1,5 M","28 sept.","https://www.instagram.com/reel/Dd1lfMBsAmP/",
    "« CRISPY kebab wrap, testé & validé, ce truc est exceptionnel » : tortillas tartinées de viande hachée épicée, roulées, coupées en tronçons et cuites au four jusqu'à croustiller. 20,3 K seulement sur TikTok (21 sept.) ; même mécanique chez @alexcookjoy (161,2 K) et @saynigkitchen (106,9 K, « viral chicken tortilla kebabs »).",
    "Le kebab wrap croustillant à la kefta : tortilla ou msemen fin, kefta de bœuf aux épices, roulé serré, coupé en tronçons, four bien chaud, sauce blanche à l'ail maison. Hook : « Le kebab qui croustille, sans broche et sans friteuse. »","Trouvaille d'Ilyes.")
add(48,"D","fa:48","Le kumpir, la pomme de terre géante d'Istanbul","@busezeynep · TikTok (Turquie) · @filizkumpir 1,8 M (2 janv. 2026)","2,6 M","23 janv. 2023","https://www.tiktok.com/@busezeynep/video/7191863454762847494",
    "Chair écrasée au beurre et au fromage dans la peau, puis garnie (kısır, maïs, olives, chou rouge, saucisse). Énorme en Turquie ; en recette française c'est encore petit : @madameyasscomedie 42,7 K, @ammey.food 17,9 K (recherche TikTok du 4 déc.). La place est libre.",
    "Le kumpir à l'algérienne : grosse pomme de terre au four, écrasée au beurre et au fromage dans la peau, garnie de kefta, hmiss, olives, maïs, harissa-mayo. Filmé comme au stand d'Ortaköy : la spatule qui écrase, les garnitures en pluie. Hook : « La pomme de terre qu'on mange à Istanbul, je la fais à ma façon. »","Idée d'Ilyes.")

if __name__ == "__main__":
    ids = [x["id"] for x in I]
    assert len(ids) == len(set(ids)), "ids en double"
    out = {"groups": [dict(k=k, t=t, d=d) for k, t, d in GROUPS], "items": I}
    sys.stdout.write(json.dumps(out, ensure_ascii=False).replace("<", "\\u003c"))
