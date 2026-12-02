# Écho V3 — reprise avec GitHub Copilot

Application Windows de dictée locale, notes Markdown, captures et petit socle personnalisable. Cette branche reprend les correctifs de la version utilisée sur le PC de Louis, jusqu'à la **livraison locale 3.0.4** (`64e7664`, 29 novembre 2026).

**Commencer par [COPILOT-REPRISE.md](COPILOT-REPRISE.md).** La branche par défaut `main` est une ligne V4 différente. Sélectionner la branche `reprise/echo-v3-copilot-20261202` pour poursuivre cette V3.

## Développer et vérifier

Prérequis de test : Node.js 24 ou ultérieur compatible avec le lockfile, Python 3.13 et NumPy. Pour le Rust natif : Windows, Rust stable et les outils C++ MSVC. Le moteur de transcription complet exige d'autres dépendances et des modèles, absents de Git.

Sous Linux, l'agent peut préparer les dépendances sans modèle ni audio :

```bash
bash scripts/prepare-copilot.sh
npm --prefix application run check
npm --prefix application test
npm --prefix application run build
.venv/bin/python scripts/test-python.py
```

Sous Windows, préparer un environnement Python de test :

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-tests.txt
npm.cmd --prefix application ci
npm.cmd --prefix application run check
npm.cmd --prefix application test
npm.cmd --prefix application run build
.venv\Scripts\python.exe scripts/test-python.py
cargo test --locked --manifest-path application/src-tauri/Cargo.toml
```

La CI [Tests Écho V3](.github/workflows/echo-v3-tests.yml) utilise la structure réelle de V3 (`application/`). Elle n'active pas le micro et ne produit pas d'installateur.

## État et limites

Les correctifs du moteur embarqué, des erreurs de chargement, des répétitions et du socle sont présents. Un EXE seul ne constitue pas une distribution complète. La préparation du moteur sur un PC neuf reste à rendre reproductible ; la traduction et la relecture du paquet local restent à vérifier.

Les numéros du package npm et de la configuration Tauri suivis sont encore historiques ; la version 3.0.4 de la livraison locale a été injectée lors de la compilation. Ne pas identifier un paquet par son nom ou par le seul `package.json` : conserver commit, version et empreinte.

Les tests unitaires ne prouvent pas la qualité au micro, l'insertion dans toutes les applications, ni l'installation sur un autre PC. Les documents plus anciens restent disponibles pour l'historique.
