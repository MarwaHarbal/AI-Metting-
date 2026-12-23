# Synthèse des exigences du TP

Le PDF fourni comporte 39 pages et vise une chaîne complète DevOps/MLOps: préparation du projet, entraînement reproductible, API FastAPI, Ruff/Black/Pytest/SonarQube, JMeter, GitHub Actions, Azure App Service avec OIDC, puis collecte Prometheus et visualisation Grafana.

## Adaptation à l’application existante

- Le TP illustre un classifieur Iris. Le projet utilise déjà deux modèles supervisés bilingues de résumé extractif et de détection actions/décisions. Le pipeline existant est conservé.
- L’API est préfixée `/api/v1`; le health check est `/api/v1/health`, la documentation `/docs` et les métriques `/metrics`. Le test de charge local utilise le health check et sa base SQLite temporaire.
- Le TP recommande 20 utilisateurs, une rampe de 5 secondes et 10 boucles, avec erreurs ≤ 1 % et P95 ≤ 500 ms. Le plan livré conserve ces paramètres.
- Le TP propose Azure App Service Python/Linux, une construction lors du déploiement, une authentification OIDC et des smoke tests. Les ressources et secrets Azure ne sont pas encore configurés.
- Pour l’évaluation de nouveaux modèles, le TP demande des expériences MLflow, la sélection selon les performances et la transmission des artefacts validés. Les changements frontend seuls ne doivent pas déclencher l’entraînement dans ce projet.
- Le TP mentionne SonarQube avec analyse du nouveau code et un Quality Gate. Un serveur SonarQube local ne serait pas accessible par un runner GitHub hébergé sans tunnel, runner autonome ou service hébergé.
- Prometheus doit scruter `/metrics`, et Grafana doit utiliser Prometheus comme source. Les configurations de provisioning sont préparées; l’exécution réelle dépend du démarrage de Docker.

## Écarts avec l’exemple pédagogique

Le TP contient des commandes Iris qui ne s’appliquent pas à l’API existante (`/predict`, `model.joblib`). Elles ne sont pas copiées dans le projet. L’API utilise actuellement une base SQLite par défaut, inadaptée à une persistance App Service; un URL de base PostgreSQL est supporté par ajout du driver, mais l’instance PostgreSQL n’est pas créée.

La mission initiale demande aussi RAGAS. Le projet n’avait pas de RAG. Un endpoint de recherche extractive, fondé sur les réunions accessibles au compte et renvoyant ses sources, est ajouté. Les métriques RAGAS LLM ne peuvent être publiées qu’après une exécution avec un évaluateur explicitement configuré; aucun score n’est encore obtenu.
