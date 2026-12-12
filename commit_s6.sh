#!/usr/bin/env bash
# Séance 6 — régénère les livrables PENDANT la séance, puis crée un commit par étape et par auteur, et le tag S6.
# Usage :  bash commit_s6.sh
# Variables utiles : SKIP_RUN=1 (ne relance pas le pipeline), FORCE=1 (ignore le contrôle d'heure),
#                    REMOTE_URL=<url du dépôt distant> (ajoute le remote et pousse la branche et le tag).
set -euo pipefail
cd "$(dirname "$0")"

# ---- Auteurs (remplacer les e-mails par ceux de vos comptes Git) ----
ADEN="Aden <avci.adem@icloud.com>"
MATHIS="Mathis <mathis@equipe03.invalid>"
RAYANE="Rayane <rayanelakhledj617@gmail.com>"
THIERRY="Thierry <Tdnicolas2020@gmail.com>"
TRAILER="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"

# ---- 1. On ne produit la soumission que pendant la séance (15:00 - 18:15) ----
now=$(date +%H%M)
if [[ "${FORCE:-0}" != "1" && ( "$now" -lt 1500 || "$now" -gt 1815 ) ]]; then
  echo "Il est $(date +%H:%M) : hors séance (15:00-18:15). Relancez pendant la séance." >&2
  exit 1
fi

# ---- 2. Exécution complète : prédictions, validation, note ----
if [[ "${SKIP_RUN:-0}" != "1" ]]; then
  .venv/bin/jupyter nbconvert --to notebook --execute --inplace S6_pipeline.ipynb
  .venv/bin/python make_note.py
fi

# ---- 3. Contrôle de conformité 6.4 ----
.venv/bin/python - <<'EOF'
import pandas as pd, numpy as np
s = pd.read_csv("S6_E03_soumission.csv"); t = pd.read_csv("data/S6_test.csv.gz", usecols=["ID"])
assert list(s.columns) == ["ID", "NUMBER_OFFERS", "P_SME"]
assert len(s) == len(t) == 479781 and set(s.ID) == set(t.ID) and not s.ID.duplicated().any()
assert s[["NUMBER_OFFERS", "P_SME"]].notna().all().all() and np.isfinite(s[["NUMBER_OFFERS", "P_SME"]]).all().all()
assert s.P_SME.between(0, 1).all()
print("Contrôle 6.4 : OK")
EOF

# ---- 4. Commits par étape ----
[[ -d .git ]] || git init -q -b main
nb_until () {   # écrit le notebook tronqué avant la section donnée (versions intermédiaires des étapes)
  .venv/bin/python - "$1" <<'EOF'
import sys, nbformat
nb = nbformat.read("S6_pipeline.ipynb", 4)
stop = sys.argv[1]
cut = next(i for i, c in enumerate(nb.cells) if c.cell_type == "markdown" and stop in c.source)
nb.cells = nb.cells[:cut]
nbformat.write(nb, "S6_pipeline.ipynb")
EOF
}
commit () { git commit -q --author="$1" -m "$2" -m "$TRAILER"; echo "commit : $2 ($1)"; }

cp S6_pipeline.ipynb /tmp/S6_pipeline_full.ipynb
trap 'cp /tmp/S6_pipeline_full.ipynb S6_pipeline.ipynb' EXIT

nb_until "# 3. Question A"
git add .gitignore JOURNAL.md S6_pipeline.ipynb
commit "$ADEN" "S6 données : rôles, chargement typé, variables ex ante"

cp /tmp/S6_pipeline_full.ipynb S6_pipeline.ipynb; nb_until "# 4. Question B"
git add S6_pipeline.ipynb outputs/A_*
commit "$MATHIS" "S6 question A : validation 2016, LightGBM L1, seuil d'usage et segments"

cp /tmp/S6_pipeline_full.ipynb S6_pipeline.ipynb
git add S6_pipeline.ipynb outputs/B_* validation_S6.csv S6_E03_soumission.csv
commit "$MATHIS" "S6 question B : trois validations, dérive, ciblage ; soumission S6_E03"

git add README.md requirements.txt JOURNAL_IA.md commit_s6.sh
commit "$RAYANE" "S6 reproductibilité : commande unique, versions figées, journal IA"

git add make_note.py S6_E03_note.pdf
commit "$THIERRY" "S6 prescription : note décisionnelle A et B"

git tag -f S6
echo "Tag S6 posé sur $(git rev-parse --short HEAD)"

if [[ -n "${REMOTE_URL:-}" ]]; then
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "$REMOTE_URL"
  git push -u origin main && git push origin S6
fi
git status --short
