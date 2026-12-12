# Journal de bord — Séance 6 (12/12/2026)

## Rôles de la séance

| Rôle | Membre |
|---|---|
| Données | Aden |
| Modélisation | Mathis |
| Reproductibilité | Rayane |
| Prescription (note) | Thierry |

## Décisions

| Heure | Auteur | Décision prise | Alternative écartée (et pourquoi) |
|---|---|---|---|
| 15:10 | Aden | Lecture avec `dtype=category` pour les qualitatives | Lecture brute : ~5× plus de mémoire |
| 15:20 | Aden | CPV découpé en niveaux 2/3/4/5 chiffres + fréquence du code complet | CPV complet en qualitative (7 768 modalités) : surapprentissage |
| 15:20 | Aden | `MAIN_ACTIVITY` : 30 modalités les plus fréquentes, reste en `OTHER` | Garder 476 modalités dont la plupart sont des erreurs de saisie |
| 15:25 | Aden | `YEAR` exclue des variables, utilisée seulement pour le découpage | `YEAR` en variable : 2017 jamais vue, pas d'extrapolation possible |
| 15:40 | Mathis | A : validation temporelle 2009-2015 → 2016 | 80/20 aléatoire : interdit (règle 7.1) et optimiste |
| 15:45 | Mathis | A : apprentissage sur `NUMBER_OFFERS` entre 1 et 50 seulement | Écrêter à 50 en gardant les 0 et les 89 500 : erreurs de saisie, hors périmètre de notation |
| 15:50 | Mathis | A : LightGBM perte L1 (cohérente avec la MAE) | Perte L2 par défaut : MAE 2,775 contre 2,534 |
| 16:00 | Mathis | A : lr 0,05, 127 feuilles, 500 marchés min. par feuille, 333 itérations | lr 0,1 / 255 feuilles : MAE 2,541 et surapprentissage dès 100 itérations ; sans CPV4/5 : 2,549 |
| 16:20 | Thierry | A : segment = pays × division CPV × type de contrat, « structurel » = ≥ 30 % d'offre unique chacune des 5 années 2012-2016 | Segment sur une seule année : instable, pourrait être un accident |
| 16:30 | Thierry | A : seuil d'action = 2 offres prédites (24 % des marchés, 52 % des offres uniques capturées) | Seuil 1,5 : plus précis mais ne capte que 35 % des offres uniques |
| 16:45 | Mathis | B : apprentissage sur les 106 189 lignes étiquetées uniquement | Imputer les manquants en « non PME » : interdit (règle 7.1) et biaisé |
| 16:55 | Mathis | B : découverte que 82 540 lignes sur 106 189 appartiennent à un avis répété (lots identiques) → ajout d'un 80/20 groupé par avis | 80/20 aléatoire seul : AUC 0,887, gonflée par les lots du même avis des deux côtés |
| 17:05 | Mathis | B : AUC déclarée = 80/20 groupé par avis, repondéré sur les pays 2017 (0,693) | Moyenne des bornes : moins justifiable |
| 17:10 | Mathis | B : 800 itérations, 63 feuilles | Modèles plus régularisés : AUC groupée plus basse (0,701-0,705) |
| 17:15 | Rayane | Commande unique `jupyter nbconvert --execute`, graine 42, LightGBM déterministe | Script séparé : doublon avec le notebook |
| 17:20 | Mathis | A : moyenne de 3 modèles (graines 42, 7, 2026) puis arrondi à l'entier, décalage 0,2 choisi sur 2015 ; MAE 2016 2,534 → 2,511 | Interactions pays × CPV3, pays × procédure, pays × acheteur : 2,538, aucun gain ; décalage choisi sur 2016 : aurait rendu le score 2016 optimiste |
| 17:25 | Mathis | B : un poids par avis (1 / nombre de lots identiques) + variables de contexte pays × secteur calculées sans étiquette ; AUC déclarée 0,693 → 0,716 | Pondération supplémentaire par la répartition des pays 2017 : 0,708 ; arbres plus petits (31 feuilles) : 0,694 |
| 17:35 | Thierry | Support de présentation de 6 diapositives, une idée et un chiffre par diapositive | Plus de diapositives : interdit (6 maximum) |
| 17:45 | Mathis | A : arbres de 255 feuilles, 50 % des variables par arbre, 300 marchés min. par feuille ; un seul modèle au lieu de 3 graines (temps) ; MAE 2016 2,511 → 2,490 | 511 feuilles (2,488 mais 1,6 fois plus long), 40 % des variables (2,502), taux 0,1 (2,516) |
| 17:55 | Mathis | B : CatBoost avec le code CPV complet en qualitative (encodage ordonné, adapté aux CPV rares), poids par avis et contexte conservés ; AUC déclarée 0,716 → 0,735 | Mélange CatBoost + LightGBM (+0,002 seulement, deux modèles à maintenir) ; CatBoost rapide pour le modèle soumis (0,719) |
| 18:00 | Rayane | Mesures de contrôle de B (optimiste, pessimiste, sans pays) avec la version rapide de CatBoost et 3 plis par pays pour tenir sous 20 min (exécution : 12 min) ; catboost ajouté à requirements.txt | Modèle complet partout : ~25 min, au-delà de la limite |
