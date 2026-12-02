# Mission de reprise Écho V3 sur GitHub

État consolidé le 2 décembre 2026. Cette préparation concerne le produit Windows V3 et conserve le travail local existant. L'agent travaille sur GitHub, sans accès au PC de Louis.

## Base exacte

- Dépôt : `Louistdg/echo`.
- Branche à sélectionner : `reprise/echo-v3-copilot-20261202`.
- Dernier commit produit repris : `64e7664a789c4db5891f236b63552c7677c15c91`.
- Ne pas choisir `main` par défaut : sa ligne V4 est différente.
- Les PR historiques #2 (correctifs V3) et #4 (CI de la ligne V4) restent séparées. Cette branche contient déjà les correctifs V3 et la dictée directe ; inutile de les recopier depuis ces PR.

## Ce qui a changé depuis le premier audit

| Commit | Résultat dans le code |
|---|---|
| `348ad26` | Composition provisoire dans le champ Windows, après les correctifs pauses/VAD/mémoire |
| `dfb43cd` | Découverte du Python et des modèles embarqués ; isolation de Python ; états du moteur honnêtes |
| `73f29b7` | Filtres contre les répétitions et hallucinations ; brouillon dans le champ désactivé par défaut, option expérimentale |
| `64e7664` | Boutons et dimensions du petit socle configurables ; bouton réglages réduit |

Le binaire 3.0.4 actuellement observé sur le PC correspond au manifeste de livraison local : 31 845 888 octets, SHA-256 `761c2ed80e2b64662b0961a3e5e281652a971512cbc3c345bb4532c7588cd765`. Il n'est pas publié ici. Son environnement, les notes et les réglages restent locaux.

Le premier diagnostic « moteur absent dans Téléchargements » a été traité depuis. Ne pas recommencer cette réparation comme si aucun correctif n'existait. Le rapport historique indique une dictée réelle et une insertion externe essayées par Louis, puis des ajustements jusqu'à 3.0.4 ; cela ne valide pas toutes les applications ni tous les scénarios. Des paragraphes de fin de cet ancien rapport sont restés antérieurs à ces essais : la présente synthèse distingue les étapes.

## Priorités encore utiles

1. **Distribution reproductible** : l'assemblage local dépend encore de copies de Python, bibliothèques et modèles déjà présents sur le PC de développement. Définir les dépendances de production et un moyen contrôlé de préparer et vérifier un paquet sur une machine neuve. Ne pas embarquer de modèles ou de binaires dans Git.
2. **Recette de dictée** : phrases successives, longues pauses, annulation, changement de champ, bruit ambiant, reprise après erreur et absence de doublons. L'aperçu dans le champ est expérimental ; préserver le mode panneau par défaut.
3. **Traduction et relecture** : les dépendances et modèles nécessaires au paquet local n'ont pas tous été validés. Montrer une indisponibilité explicite au lieu d'un faux succès.
4. **Livraison et documentation** : version source cohérente, manifeste, procédure d'installation et désinstallation qui conserve les données. Ne pas publier de release avant recette.

## Première mission proposée à Copilot

Préparer la vérification d'une distribution V3 complète, utilisable hors du PC de développement. Commencer par un audit des ressources réellement chargées par le code, puis ajouter un outil de diagnostic **en lecture seule** et un guide de construction du paquet.

L'outil doit vérifier un dossier de paquet explicitement fourni : EXE, scripts, Python embarqué, dépendances du moteur et modèles base/small. Il doit donner un résultat structuré, des manques précis et un code de sortie non nul si un élément requis manque. Un mode statique doit fonctionner sans lancer de programme du paquet ; un éventuel contrôle d'exécution doit être explicite, sans micro, sans téléchargement et avec délai maximal. Distinguer les fonctions optionnelles de traduction/relecture.

Les tests utilisent des dossiers temporaires et de petites fixtures, pas les fichiers de Louis ni un modèle de plusieurs centaines de Mo. Documenter les sources officielles nécessaires pour la construction ultérieure. Ne pas inventer d'empreintes et ne pas installer globalement de runtime. Ne pas changer le moteur ou l'interface de dictée pour cette première PR.

Résultat attendu : une PR ciblée vers cette branche, des diagnostics testés (paquet incomplet, absence de modèles, validation statique), les tests existants conservés, et une liste claire de ce qui nécessite encore un essai Windows réel.

## Travail dans le cloud

Lire `.github/copilot-instructions.md`. Préparer les outils avec `bash scripts/prepare-copilot.sh`, puis lancer les commandes du README. Cette préparation est explicite et ne dépend pas d'un workflow de démarrage Copilot situé sur `main`.

La CI Windows vérifie le Rust ; les tests frontend/Python sont utilisables dans le cloud Linux. Ne pas modifier le pare-feu, enregistrer le PC comme runner, demander des secrets, toucher à d'autres projets ou prétendre avoir utilisé le microphone de Louis.

Les chiffres historiques de la dernière reprise étaient : Node 26, Python 34, Rust 88 réussis et un test natif ignoré. Consigner les résultats de la révision effectivement testée ; ces nombres ne dispensent pas de lancer les commandes.

Lors de la préparation du 2 décembre, une installation neuve des dépendances a passé : vérification Svelte/TypeScript (0 erreur, 0 avertissement), 26 tests Node, compilation frontend et 34 tests Python (23 worker + 11 VAD). La validation Rust de cette préparation est confiée à la CI Windows.

`npm audit` sur le lockfile existant signale aussi 3 dépendances concernées : `@sveltejs/kit` (élevé), `@sveltejs/adapter-static` (modéré, dépendance) et `cookie` (faible). Leur impact sur l'application Tauri statique reste à examiner. Prévoir une PR distincte de mise à jour compatible et de validation ; ne pas appliquer `npm audit fix --force` pendant le chantier de diagnostic du paquet.

Références de configuration : [consignes de dépôt Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) et [environnements Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment). Le fichier de setup Actions exige une présence sur la branche par défaut et ne configure pas les cloud sandboxes : ici la préparation explicite évite de modifier la ligne V4.

## Continuer avec Louis

Après la PR, donner en français : résultat concret, fichiers modifiés, tests lancés, limites et prochain essai recommandé. Louis peut commenter dans la PR pour poursuivre. Ne pas fusionner ni publier automatiquement.
