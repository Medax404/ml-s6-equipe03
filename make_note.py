"""Génère S6_E03_note.pdf (note décisionnelle A et B) à partir des sorties du notebook.
À lancer après le notebook :  .venv/bin/python make_note.py
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, Image, KeepTogether)

EQUIPE = "03"
import csv as _csv
_r = next(_csv.DictReader(open("outputs/A_regle_2017.csv")))
N17 = f"{int(_r['n_signales_2017']):,}".replace(",", " ")
P17 = round(100 * int(_r["n_signales_2017"]) / int(_r["n_test_2017"]))
OUT = f"S6_E{EQUIPE}_note.pdf"

ss = getSampleStyleSheet()
body = ParagraphStyle("b", parent=ss["Normal"], fontName="Helvetica", fontSize=8.8, leading=11.2, spaceAfter=3)
small = ParagraphStyle("s", parent=body, fontSize=7.6, leading=9.4, textColor=colors.HexColor("#444444"))
h1 = ParagraphStyle("h1", parent=body, fontName="Helvetica-Bold", fontSize=13, leading=16, spaceAfter=2)
h2 = ParagraphStyle("h2", parent=body, fontName="Helvetica-Bold", fontSize=10.5, leading=13, spaceBefore=6,
                    spaceAfter=3, textColor=colors.HexColor("#1F3A5F"))
h3 = ParagraphStyle("h3", parent=body, fontName="Helvetica-Bold", fontSize=9, leading=11, spaceBefore=4, spaceAfter=2)
answer = ParagraphStyle("a", parent=body, fontName="Helvetica-Bold", backColor=colors.HexColor("#EEF3F8"),
                        borderPadding=(4, 4, 4, 4), spaceBefore=2, spaceAfter=6)
cell = ParagraphStyle("c", parent=body, fontSize=7.6, leading=9, spaceAfter=0)
cellb = ParagraphStyle("cb", parent=cell, fontName="Helvetica-Bold")


def P(t, s=body):
    return Paragraph(t, s)


def table(rows, widths, head=True):
    data = [[Paragraph(str(c), cellb if (head and i == 0) else cell) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, hAlign="LEFT")
    st = [("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#B0B7C3")),
          ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
          ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]
    if head:
        st.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE4EE")))
    t.setStyle(TableStyle(st))
    return t


story = []
story += [
    P("Note décisionnelle — Séance 6 : concurrence (A) et accès des PME (B)", h1),
    P("À l'attention du directeur de l'Observatoire européen de la commande publique · Équipe 03 · 12 décembre 2026 · "
      "Dépôt : github.com/Medax404/ml-s6-equipe03 (tag S6)", small),
    P("Tous les chiffres sont reproduits par la commande du README (graine 42). « Marché » désigne une ligne "
      "d'attribution. Les performances sont mesurées sur 2016, année que les modèles n'ont pas vue à l'entraînement.", small),
]

# ---------------------------------------------------------------- A
story += [
    P("A. Où la concurrence est-elle structurellement faible, et où concentrer la publicité ?", h2),
    P(f"Réponse : cibler en priorité les fournitures médicales en Pologne (CPV 33) : 60 403 des {N17} avis 2017 que "
      "notre modèle signale à 2 offres ou moins s'y trouvent, dans un segment où 48,5 % des marchés (162 328 sur "
      "334 990) n'ont reçu qu'une offre chaque année de 2012 à 2016.", answer),

    P("Recommandation", h3),
    P("<b>Action :</b> à chaque publication d'avis, calculer le nombre d'offres prédit ; si la prédiction est "
      "<b>inférieure ou égale à 2 offres</b>, déclencher un effort de publicité (diffusion élargie, relance des "
      "fournisseurs du secteur). <b>Cible et volume :</b> sur les 479 781 marchés 2017, la règle signale "
      f"{N17} marchés ({P17} %). Les moyens étant limités, on traite d'abord les cinq segments du tableau ci-dessous "
      "(66 289 marchés signalés), puis les 18 autres segments structurellement faibles listés dans "
      "<i>outputs/A_segments_faible_concurrence.csv</i>. <b>Horizon :</b> 12 mois (avis publiés en 2018). "
      "<b>Indicateur de suivi :</b> part de marchés à offre unique dans les segments ciblés, comparée à leur niveau "
      "2012-2016 (47 à 51 % pour la Pologne CPV 33)."),
    P("Pour savoir si la publicité a un effet, et pas seulement constater une évolution, nous recommandons de "
      "<b>laisser sans action un groupe témoin tiré au hasard de 20 % des avis signalés</b> : la différence de part "
      "d'offre unique entre avis traités et témoins mesurera l'effet. Sans ce témoin, aucune baisse ne pourra être "
      "attribuée à la publicité."),

    P("Segments à concurrence structurellement faible (classés par priorité)", h3),
    P("Définition : pays × division CPV × type de contrat, variables connues à la publication. « Structurel » : au moins "
      "200 marchés et au moins 30 % de marchés à offre unique <u>chacune</u> des cinq années 2012-2016 (moyenne de "
      "tous les marchés : 29,0 % sur 1 553 264). 23 segments remplissent ce critère. Priorité = nombre d'avis 2017 "
      "signalés par la règle.", small),
    table([
        ["Rang", "Segment", "Marchés 2012-16", "Offres médiane", "Offre unique (nb, %)", "Min–max annuel",
         "Avis 2017 signalés"],
        ["1", "Pologne · fournitures médicales et pharmaceutiques (CPV 33) · fournitures", "334 990", "2",
         "162 328 (48,5 %)", "47,1 – 50,9 %", "60 403 sur 78 133"],
        ["2", "Pologne · services agricoles, forestiers, espaces verts (CPV 77) · services", "19 709", "1",
         "11 209 (56,9 %)", "50,3 – 66,4 %", "2 146 sur 2 913"],
        ["3", "Pologne · réparation et maintenance (CPV 50) · services", "10 229", "1", "5 233 (51,2 %)",
         "49,4 – 54,9 %", "1 701 sur 2 155"],
        ["4", "Hongrie · fournitures médicales (CPV 33) · fournitures", "6 166", "2", "2 597 (42,1 %)",
         "32,5 – 46,9 %", "1 109 sur 1 964"],
        ["5", "Pologne · équipements de laboratoire et de précision (CPV 38) · fournitures", "11 875", "1",
         "7 567 (63,7 %)", "59,4 – 67,2 %", "930 sur 960"],
    ], [1.1 * cm, 5.6 * cm, 1.9 * cm, 1.6 * cm, 2.6 * cm, 2.3 * cm, 2.7 * cm]),
    Spacer(1, 3),
    P("Hors pays, la même faiblesse se retrouve dans plusieurs secteurs européens en procédure ouverte : équipements "
      "de laboratoire (CPV 38, 48,2 % d'offre unique sur 27 963 marchés), services d'éducation (CPV 80, 48,1 % sur "
      "34 831), fournitures médicales (CPV 33, 36,9 % sur 566 108). Les services informatiques en procédure négociée "
      "sans publication (96,2 % sur 4 402) sont exclus : l'absence de publicité y est voulue par la procédure.", small),

    P("Preuve : performance validée sur 2016 (336 034 marchés de 1 à 50 offres)", h3),
    table([
        ["Méthode", "Erreur moyenne (MAE, en offres)", "Gain vs naïf"],
        ["Naïf : toujours 3 offres (médiane)", "3,22", "—"],
        ["Médiane de chaque pays", "3,10", "3,7 %"],
        ["Notre modèle sans la variable pays", "2,71", "15,9 %"],
        ["Notre modèle complet, arrondi à l'entier (déclaré pour 2017)", "2,49", "22,7 %"],
        ["Règle « ≤ 2 offres prédites » sur 2016", "80 717 signalés : 47 668 à offre unique (59,1 %, contre 27,7 % au hasard)",
         "51 % des 93 063 offres uniques captées"],
    ], [6.0 * cm, 7.0 * cm, 4.5 * cm]),
    Spacer(1, 2),
    P("La MAE (écart moyen absolu entre offres prédites et réelles) a été retenue parce qu'une erreur de 10 offres "
      "sur un gros appel d'offres ne doit pas peser plus qu'elle ne coûte : le modèle est entraîné à viser la valeur "
      "médiane, pas la moyenne tirée par quelques marchés à des centaines d'offres. Le modèle soumis (arbres à 255 feuilles, chacun ne voyant "
      "que la moitié des variables) est arrondi à l'entier puisque le nombre d'offres en est un ; le réglage de l'arrondi a été choisi "
      "sur 2015, sans regarder 2016. Le seuil de 2 offres est un compromis : à 1,5 offre la règle est plus précise "
      "(68,7 %) mais ne capte que 35 % des offres uniques ; à 3 offres elle capte 77 % mais signale la moitié des "
      "marchés, ce qui dilue l'effort.", small),

    P("Limites et conditions d'invalidation", h3),
    P("1) La liste est dominée par la Pologne, qui représente 110 892 des 479 781 avis 2017 : une partie du signal "
      "est nationale (pratiques de déclaration comprises). Le modèle reste toutefois meilleur que la médiane par pays "
      "même sans connaître le pays (2,71 contre 3,10), ce qui montre qu'il exploite l'objet du marché et la procédure. "
      "2) Le modèle repère des marchés où la concurrence <i>est</i> faible ; il ne dit pas que la publicité la "
      "renforcera, d'où le groupe témoin. 3) <b>La recommandation tombe si</b> la précision de la règle sur les "
      "avis 2017 attribués descend sous 45 % (contre 59,1 % en 2016), ou si la part d'offre unique du segment 1 sort de "
      "la fourchette 47-51 % observée depuis 2012 sans action de notre part : la faiblesse ne serait plus structurelle."),
]

story.append(PageBreak())
# ---------------------------------------------------------------- B
story += [
    P("B. Quels marchés sont les moins susceptibles d'être remportés par une PME ?", h2),
    P("Réponse : en ciblant les 20 % de marchés au score PME le plus bas (95 958 avis en 2017), on attend capter "
      "environ 33 % des marchés non attribués à une PME, contre 20 % par un tirage au hasard, soit 1,7 fois mieux. "
      "Le matériel médical en représente 44 % (42 678 avis).", answer),

    P("Recommandation", h3),
    P("<b>Action :</b> concentrer les actions d'accès des PME (allotissement, simplification des exigences de capacité, "
      "information des PME du secteur) sur les avis dont la probabilité PME prédite est <b>inférieure ou égale à 0,28</b>. "
      "<b>Volume :</b> 95 958 des 479 781 avis 2017 (20 %). <b>Profil :</b> 42 678 avis de la division CPV 33 (matériel "
      "médical), 59 482 fournitures (62 %, contre 59 % de l'ensemble) ; principaux pays : Pologne (28 452), France "
      "(18 261), Espagne (12 097), Italie (6 469). <b>Horizon :</b> 12 mois. <b>Indicateur :</b> part des marchés "
      "ciblés effectivement remportés par une PME, à comparer à un groupe témoin de 20 % des avis ciblés laissés sans "
      "action, tiré au hasard."),
    P("<b>Pourquoi 20 % et pas plus :</b> parmi les marchés ciblés, 82 % ne vont pas à une PME (3 504 sur 4 248 en "
      "validation, contre 49,5 % en moyenne). Une action sur un marché qui serait allé à une PME de toute façon est un "
      "coût perdu. Entre 10 et 20 % de ciblage, chaque marché ajouté est encore non-PME à 82 % ; entre 20 et 30 %, à "
      "59 % seulement, et entre 30 et 40 % à 54 %, près de la moyenne (49,5 %). Au-delà de 20 %, l'action rapporte "
      "à peine plus qu'un tirage au hasard. Si l'action est peu coûteuse, on peut monter à 30 % (143 940 avis, seuil 0,37)."),

    P("Preuve : trois mesures de validation qui encadrent le résultat attendu en 2017", h3),
    table([
        ["Mesure (106 189 marchés étiquetés 2015-2016)", "AUC", "Ce qu'elle représente"],
        ["Naïf : même probabilité pour tous", "0,50", "aucune capacité à classer"],
        ["Découpage aléatoire 80/20", "0,86", "trop optimiste : des lots d'un même avis sont des deux côtés"],
        ["Découpage 80/20 par avis, pondéré comme les pays de 2017 (déclaré)", "0,73", "avis jamais vus : notre estimation pour 2017"],
        ["Découpage par pays (pays jamais vus)", "0,56", "borne basse : nouvelle population déclarante"],
        ["Ciblage des 20 % les plus bas (validation par avis / par pays)", "—",
         "33 % des non-PME du jeu de validation captés (3 504 marchés) / 23 % (11 866 sur 52 504), contre 20 % au hasard"],
    ], [7.2 * cm, 1.2 * cm, 9.1 * cm]),
    Spacer(1, 2),
    P("L'AUC est la probabilité qu'un marché non-PME tiré au hasard reçoive un score plus bas qu'un marché PME : "
      "0,5 = hasard, 1 = classement parfait. Elle évalue ce qui sert la décision, l'ordre de priorité des marchés, "
      "sans dépendre d'un seuil fixé à l'avance. 82 540 des 106 189 lignes étiquetées appartiennent à un avis "
      "comportant plusieurs lots identiques : c'est pourquoi la mesure aléatoire (0,86) n'est pas retenue. Pour la même "
      "raison, le modèle (CatBoost, adapté aux nombreux codes CPV rares) compte chaque avis une seule fois à l'apprentissage, et il utilise des variables de contexte "
      "(volume d'avis du pays dans le secteur, part de fournitures du pays…) calculées sans aucune étiquette.", small),

    P("Dérive 2016 → 2017 et dépendance au pays", h3),
    P("La population qui déclare l'information PME change fortement. Un classifieur distingue les marchés étiquetés de "
      "2016 de ceux de 2017 avec une AUC de 0,95 (0,94 sans le pays) : les deux populations sont très différentes. "
      "La France pèse 44 % des étiquettes 2016 (46 696) mais 18 % des avis 2017 (88 131) ; la Roumanie compte 4 "
      "marchés étiquetés pour 41 150 avis 2017, la Lituanie et la Croatie aucun pour 10 446 et 7 850 avis. Pour ces "
      "pays, le score repose uniquement sur l'objet du marché, l'acheteur et la procédure : c'est la situation que "
      "mesure la borne basse (0,56). Nous avons donc déclaré une performance de 0,73, et non 0,86."),
    P("Le pays seul classe mal (AUC 0,57) ; le modèle sans la variable pays atteint 0,71, contre 0,73 avec : "
      "l'information vient de l'objet du marché, de l'acheteur et de la procédure, pas de la nationalité. Le ciblage "
      "n'est donc pas une liste de pays déguisée, même si certains pays y sont plus présents."),

    P("Limites et conditions d'invalidation", h3),
    P("1) L'AUC 2017 attendue se situe entre 0,56 et 0,73 ; nous annonçons 0,73, sans doute un peu optimiste. 2) Le score décrit qui gagne les "
      "marchés aujourd'hui ; il ne dit pas qu'une action changerait le gagnant, d'où le groupe témoin. 3) Les "
      "étiquettes manquent de façon non aléatoire : un acheteur qui déclare la taille du titulaire n'est pas un "
      "acheteur quelconque. <b>La recommandation tombe si</b> le score public 2017 publié en S7 est inférieur à "
      "0,62 (le ciblage n'apporterait plus qu'environ 1,2 fois le hasard), ou si, dans le groupe ciblé, la part de "
      "marchés non-PME observée en 2018 descend sous 60 %. Elle doit être revue si la part de la France dans les "
      "marchés étiquetés change de plus de 10 points, car le modèle a appris surtout sur des marchés français."),
]

story.append(PageBreak())
# ---------------------------------------------------------------- Annexe
story += [
    P("Annexe — graphiques et validation déclarée", h2),
    table([
        ["Question", "Métrique", "Validation 2016", "Baseline naïf 2016", "Protocole"],
        ["A", "MAE", "2,490", "3,221", "entraînement 2009-2015, validation 2016, 336 034 marchés de 1 à 50 offres ; LightGBM, arrondi"],
        ["B (déclaré)", "AUC", "0,735", "0,500", "80/20 par avis, pondéré pays 2017 (21 239 marchés)"],
        ["B optimiste", "AUC", "0,862", "0,500", "80/20 aléatoire stratifié"],
        ["B par avis", "AUC", "0,737", "0,500", "80/20 par avis, sans pondération"],
        ["B pessimiste", "AUC", "0,563", "0,500", "groupes de pays, 3 plis (106 189 marchés)"],
    ], [2.2 * cm, 1.6 * cm, 2.4 * cm, 2.8 * cm, 8.5 * cm]),
    Spacer(1, 8),
]
imgs = Table([[Image("outputs/A_stabilite_segments.png", width=9.6 * cm, height=5.2 * cm),
               Image("outputs/B_courbe_capture.png", width=7.0 * cm, height=5.6 * cm)]],
             colWidths=[9.9 * cm, 7.6 * cm])
story += [imgs,
          P("Gauche : part de marchés à offre unique par année pour les 5 segments prioritaires (ligne grise : moyenne "
            "de tous les marchés). Droite : part des marchés non-PME captés selon la part des marchés ciblés ; la "
            "diagonale correspond au hasard.", small),
          Spacer(1, 6),
          Image("outputs/A_courbe_validation.png", width=9 * cm, height=5.25 * cm),
          P("Erreur de validation 2016 du modèle A selon le nombre d'itérations : minimum à 770 itérations (847 pour le "
            "modèle final, entraîné sur 15 % de données en plus).", small)]


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(colors.grey)
    label = "Annexe" if doc.page == 3 else f"Page {doc.page} / 2 (+ annexe)"
    canvas.drawRightString(A4[0] - 1.5 * cm, 1 * cm, f"Équipe 03 · Note S6 · {label}")
    canvas.restoreState()


doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=1.6 * cm, rightMargin=1.6 * cm,
                        topMargin=1.4 * cm, bottomMargin=1.5 * cm, title="Note décisionnelle S6 — Équipe 03",
                        author="Équipe 03")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("écrit :", OUT)
