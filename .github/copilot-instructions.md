# Écho V3 : consignes de travail

Répondre et rédiger les comptes rendus en français. Écho V3 est une application Windows native de dictée locale, notes et captures, en Tauri 2, SvelteKit et Rust avec un worker Python faster-whisper.

Lire `COPILOT-REPRISE.md` avant de travailler. Cette branche reprend le produit V3 jusqu'au commit `64e7664` (livraison locale 3.0.4). La branche `main` appartient à une autre ligne V4 : ne pas la fusionner ou remplacer V3 automatiquement. Les documents d'octobre et les chemins personnels qu'ils contiennent sont historiques, pas des prérequis du cloud.

## Structure et commandes

- Frontend et package npm : `application/` ; utiliser son `package-lock.json`.
- Rust/Tauri : `application/src-tauri/` ; utiliser `Cargo.lock` et Rust stable.
- Worker et tests Python : `moteur/`.
- Préparer l'environnement Linux de Copilot : `bash scripts/prepare-copilot.sh`.
- Interface : `npm --prefix application run check`, `npm --prefix application test`, `npm --prefix application run build`.
- Tests Python sans modèle : `.venv/bin/python scripts/test-python.py` sous Linux ; `.venv\Scripts\python.exe scripts/test-python.py` sous Windows.
- Rust sous Windows : `cargo test --locked --manifest-path application/src-tauri/Cargo.toml`.
- La CI `echo-v3-tests.yml` effectue les contrôles Windows. L'absence des bibliothèques graphiques Linux n'autorise pas à retirer du code Windows ou à transformer un échec en succès.

Les tests Python n'exigent que NumPy, installé via `requirements-tests.txt`. Ne pas confondre ces dépendances avec celles du moteur complet : Python compatible, faster-whisper, ctranslate2, onnxruntime, modèles base/small et ressources de traduction sont des sujets de distribution distincts. Aucun modèle, EXE, audio, réglage utilisateur ou secret ne doit être ajouté à Git.

## Comportements à préserver

- Conserver les notes, captures et prises de récupération ; aucune écriture destructive silencieuse.
- Une finalisation insère une seule fois. L'annulation et le changement de champ ne doivent jamais envoyer du texte dans une autre fenêtre.
- Garder les contrôles de premier plan et les protections du test d'insertion Windows. Ce test est ignoré sans fenêtre de recette explicitement identifiée ; ne pas le rendre artificiellement vert.
- Le moteur embarqué et les modèles hors ligne doivent être trouvés sans les caches du PC de développement. Un chargement échoué doit rester une erreur visible.
- Depuis 3.0.3, le brouillon dans le champ est expérimental et désactivé par défaut ; l'aperçu reste disponible dans le panneau. Ne pas réactiver automatiquement cette option.
- Préserver les filtres contre répétitions et hallucinations sans supprimer les répétitions françaises légitimes.
- Préserver le socle personnalisable (`quick_tools`, `quick_size`), les notes et les captures.

## Validation et livraison

Faire des changements ciblés, accompagnés des vérifications adaptées. Distinguer tests simulés, transcription de fichier, vrai micro et insertion Windows. Le cloud n'a pas accès au microphone ni aux dossiers personnels de Louis ; ne jamais annoncer leur validation depuis une CI.

Ouvrir une PR vers la branche de reprise indiquée dans la mission, avec résultats, commandes et limites. Ne pas fusionner automatiquement, publier une release, changer la branche par défaut, modifier des services externes ni toucher à un autre projet.
