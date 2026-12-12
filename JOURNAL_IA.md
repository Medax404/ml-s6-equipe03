# Journal d'usage de l'IA générative — Séance 6

Format de l'annexe E du guide. Aucune prédiction chiffrée soumise n'a été produite par un modèle génératif :
elles sont toutes calculées par le code du notebook (LightGBM et CatBoost).

| Date | Outil et version | Tâche confiée | Ce qui a été retenu | Ce qui a été rejeté et pourquoi |
|---|---|---|---|---|
| 12/12/2026 | Claude Code (Claude Opus 5.5) | Écriture du notebook `S6_pipeline.ipynb` : chargement, préparation, modèles A et B, validations, contrôle de conformité | Structure du notebook, préparation des variables, perte L1 pour A, trois validations pour B, tableaux de `outputs/` | Premier réglage de A (lr 0,1, 255 feuilles) : surapprentissage visible sur la courbe 2016 |
| 12/12/2026 | Claude Code (Claude Opus 5.5) | Diagnostic de l'écart entre AUC 80/20 aléatoire (0,887) et AUC par pays (0,59) | Détection des lots dupliqués d'un même avis, ajout d'un 80/20 groupé par avis | Score déclaré « milieu de l'intervalle » : remplacé par une mesure dont on sait expliquer le protocole |
| 12/12/2026 | Claude Code (Claude Opus 5.5) | README, requirements.txt, squelette des journaux | Commande unique, versions figées | — |
| 12/12/2026 | Claude Code (Claude Opus 5.5) | Rédaction de la note décisionnelle A et B (`make_note.py` → PDF), à partir des seuls tableaux produits par le notebook | Structure imposée (réponse, recommandation, preuve, limites), seuil de 2 offres pour A, ciblage de 20 % pour B, groupe témoin pour éviter toute affirmation causale | Ciblage à 30 % pour B comme recommandation principale : au-delà de 30 %, chaque marché ajouté n'est non-PME qu'à 53 %, à peine plus que la moyenne (49,5 %) ; exclusion des services informatiques en procédure négociée sans publication (absence de publicité voulue par la procédure) |
| 12/12/2026 | Claude Code (Claude Opus 5.5) | Amélioration des scores A et B, mise à jour de la note, présentation PowerPoint | Moyenne de 3 graines et arrondi pour A ; poids par avis et variables de contexte pour B ; présentation de 6 diapositives | Interactions de variables pour A (aucun gain), double pondération pour B (moins bon) |
| 12/12/2026 | Claude Code (Claude Opus 5.5) | Deuxième série d'améliorations et mise à jour de la note et de la présentation | Arbres plus grands avec 50 % des variables pour A ; CatBoost avec CPV complet pour B | Mélange de deux modèles pour B (gain négligeable), arbres de 511 feuilles pour A (trop lent) |

_Chaque membre doit pouvoir expliquer chaque cellule du notebook (oral individuel, section 8.6)._
