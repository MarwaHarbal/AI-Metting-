# Plan de déploiement — AI-Powered Meeting Assistant

## État initial observé

L’archive comprend une application FastAPI en Python, une interface React/TypeScript servie par Vite, une base SQLite locale, deux modèles de classification/résumé compressés et des rapports d’évaluation préexistants. Le README décrit les fonctionnalités de comptes, d’équipes, de réunions, de transcription locale Faster-Whisper et d’export. Le code et les configurations doivent encore être audités avant de conclure que toutes ces fonctions sont sûres pour une exposition publique.

Le dépôt de travail a été créé à partir de l’archive dans `AI-Meeting-Assistant/`. À l’ouverture, le dossier parent ne contenait aucun commit local (branche `master`). L’archive comporte `meetings.db` et un répertoire `private_audio/`; ces éléments seront exclus des commits et le contenu audio ne sera ni publié ni reproduit dans les captures. Les rapports ML fournis décrivent un jeu synthétique et des scores déjà obtenus; ils ne prouvent pas qu’un nouvel entraînement ou une nouvelle évaluation a été exécuté dans cette mission.

Le PDF du TP (39 pages) a été lu. Il demande une chaîne CI, CT, CD, qualité, performances, Azure, Prometheus et Grafana avec des paramètres spécifiques. L’adaptation et les écarts connus sont consignés dans `docs/TP_ANALYSIS.md`.

## Composants existants

- `backend/app/`: API FastAPI, accès SQLite/SQLAlchemy, schémas, collaboration, audio et export.
- `backend/tests/`: tests de collaboration et vérification audio existante.
- `frontend/src/`: interface React/TypeScript; tests JavaScript et smoke browser.
- `ml/`: pipeline, entraînement, checkpoints gzip et rapports d’expériences.
- `sample_data/`: exemples de transcription FR/EN.
- `frontend/dist/`: build précompilé présent dans l’archive.

## Éléments à intégrer ou corriger

1. Auditer les routes, l’authentification, les migrations et les dépendances avant exposition publique; établir une configuration de test isolée.
2. Ajouter les configurations Ruff/Black, Pytest et couverture, puis une CI GitHub Actions reproductible.
3. Examiner le modèle ML et le jeu synthétique avant de définir un CT MLflow; enregistrer les métriques réelles uniquement lors d’une exécution réelle.
4. Vérifier l’existence d’un RAG. S’il est absent, concevoir une recherche de réunions limitée par les permissions avant d’évaluer avec RAGAS; ne pas annoncer d’évaluation ou de score sans exécution et préciser toute dépendance d’évaluateur externe.
5. Créer un scénario JMeter limité et reproductible, séparant les requêtes textuelles de la transcription audio.
6. Ajouter la configuration de métriques et un tableau de bord Prometheus/Grafana pour un environnement réellement instrumenté.
7. Rédiger un rapport LaTeX/PDF et un résumé final basés exclusivement sur les preuves obtenues.

## Architecture cible

GitHub Actions exécute les contrôles Python (Ruff, Black, Pytest/couverture) et les vérifications frontend. Le CT MLflow ne se déclenche qu’aux changements pertinents du code/données ML ou manuellement. Une fois l’application sécurisée, le backend FastAPI et le frontend sont déployés séparément ou selon une architecture statique adaptée. Prometheus collecte les métriques exposées par l’API et Grafana les visualise. SonarQube reste l’outil demandé; SonarCloud ne sera pas substitué sans accord explicite.

## Étapes d’exécution

1. Analyser le PDF, le code, les dépendances, la configuration et le contenu sensible; créer une liste de risques.
2. Préparer l’application et les tests isolés; corriger les défauts bloquants sans supprimer de fonctionnalités.
3. Configurer Ruff, Black, Pytest, couverture et workflows CI; vérifier les exécutions locales et distantes.
4. Mettre en place le CT MLflow et, si justifié, le RAG/RAGAS avec preuves reproductibles.
5. Écrire les plans JMeter et mesurer les performances dans un environnement identifié.
6. Examiner les dépôts GitHub existants avant toute création/push; configurer l’OIDC et le CD après vérification des accès.
7. Chiffrer les coûts Azure et des services de monitoring avant création de ressources; obtenir l’accord avant toute ressource payante.
8. Vérifier l’application, le CD et les métriques en production, puis produire les captures et le rapport.

## Limitations et validations

- Le dépôt `MarwaHarbal/AI-Metting-` est déjà présent sur GitHub, public et vide. Le dépôt local n’a pas encore de remote ou de commit.
- `gh` et Azure CLI ne sont pas disponibles dans le PATH. La session GitHub de Chrome a été utilisée en lecture seule pour examiner le dépôt.
- Docker Desktop ne tournait pas; les conteneurs Prometheus/Grafana ne sont donc pas exécutés.
- Le JMeter a été exécuté et mesuré localement. MLflow a enregistré les runs, mais son UI Windows n’a pas encore répondu au smoke test.
- Les résultats détaillés et écarts constatés sont dans `docs/execution-evidence.md`.
- Il n’y a pas d’autorisation de dépense: aucun service Azure payant, SonarCloud hébergé, ou hébergement Grafana ne sera créé sans estimation et confirmation.
- Les secrets Azure/GitHub, les fichiers `.env`, la base locale et les enregistrements ne doivent jamais entrer dans Git ou le rapport.
- Les livrables de production et captures ne pourront être déclarés achevés qu’après exécution et vérification des services concernés.
