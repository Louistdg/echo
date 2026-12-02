#!/usr/bin/env bash
# Environnement de tests Linux du cloud : aucun micro, modele ou paquet Windows.
set -euo pipefail
cd "$(dirname "$0")/.."
command -v node >/dev/null
command -v npm >/dev/null
command -v python3 >/dev/null
python3 -m venv .venv
.venv/bin/python -m pip install --disable-pip-version-check -r requirements-tests.txt
npm --prefix application ci
printf '%s\n' 'Environnement prêt. Commandes de vérification : README.md.'
