# Projet ML — Séance 6 (questions A et B)

Observatoire européen de la commande publique.
- **A** : nombre d'offres `NUMBER_OFFERS` (régression, MAE)
- **B** : probabilité d'attribution à une PME `P_SME` (classification, AUC)

## Installation (une fois)

```bash
python3.14 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Placer les fichiers de la séance, **sans les renommer**, dans `data/` :
`data/S6_train.csv.gz`, `data/S6_test.csv.gz`, `data/S6_exemple_soumission.csv`.

## Commande unique

```bash
.venv/bin/jupyter nbconvert --to notebook --execute --inplace S6_pipeline.ipynb
```

Durée mesurée : ~12 minutes sur un portable 8 cœurs (limite : 20 min). Aucun accès réseau, aucun modèle
pré-entraîné rechargé : tout est réentraîné à chaque exécution. Graine unique `SEED = 42` (LightGBM en mode déterministe, CatBoost à graine fixée).

## Ce que la commande réécrit

| Fichier | Contenu |
|---|---|
| `S6_E{EQUIPE}_soumission.csv` | 479 781 lignes, colonnes `ID, NUMBER_OFFERS, P_SME` (contrôle de conformité 6.4 exécuté à la fin du notebook) |
| `validation_S6.csv` | scores de validation déclarés (A + trois mesures pour B) |
| `outputs/` | tableaux CSV et graphiques utilisés dans la note décisionnelle |

Le numéro d'équipe se règle dans la première cellule de code (`EQUIPE = "03"`).

## Note décisionnelle

Après le notebook, `S6_E03_note.pdf` est régénérée à partir des tableaux de `outputs/` :

```bash
.venv/bin/python make_note.py
```

## Organisation du notebook `S6_pipeline.ipynb`

0. Paramètres et graines
1. Chargement et typage (`category`)
2. Variables ex ante (CPV hiérarchique, regroupement de `MAIN_ACTIVITY`, indicateurs Y/N)
3. A — validation temporelle 2009-2015 → 2016, LightGBM perte L1, seuil d'usage, segments structurellement faibles
4. B — apprentissage sur les seules lignes étiquetées, diagnostic de dérive, trois validations (80/20 aléatoire,
   80/20 groupé par avis, groupes de pays), règle de ciblage
5. `validation_S6.csv`
6. Soumission + contrôle de conformité

## Résultats de validation (2016)

| Question | Métrique | Modèle | Baseline naïf |
|---|---|---|---|
| A | MAE | 2,490 | 3,221 |
| B (déclaré) | AUC | 0,735 | 0,500 |
| B optimiste (80/20 aléatoire) | AUC | 0,862 | 0,500 |
| B pessimiste (pays inconnus) | AUC | 0,563 | 0,500 |

## Dépôt Git (séance)

Pendant la séance (15:00-18:15), une seule commande relance le pipeline et la note, exécute le contrôle 6.4,
crée un commit par étape au nom de son auteur et pose le tag `S6` :

```bash
REMOTE_URL=<url-du-depot> bash commit_s6.sh
```
