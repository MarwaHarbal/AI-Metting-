# Éléments d’exécution observés

## Vérifications locales

- Frontend: `npm test` — 2 tests réussis; `npm run build` réussi.
- Backend/ML: `pytest` — 11 tests réussis; couverture globale mesurée: 71 %.
- Ruff: vérification E/F/I réussie. Black: 18 fichiers vérifiés conformes.
- Entraînement réel via `python -m ml.train` sur le corpus synthétique intégré (64 réunions train, 12 validation, 16 test; 448/72/112 phrases). Résultats test: résumé F1 0,9655; actions/décisions macro F1 0,9434; actions F1 1,0; décisions F1 0,8571.
- Deux exécutions MLflow ont été enregistrées localement avec paramètres, métriques, rapport et modèle JSON. Le serveur MLflow Windows a été essayé avec un worker; il annonce son démarrage mais ferme le listener avant de répondre au smoke test HTTP. Les exécutions restent consultables depuis `mlflow.db` local.
- API locale: `/api/v1/health` et `/metrics` HTTP 200. Le frontend compilé est servi depuis l’application FastAPI.
- JMeter 5.6.3: 200 requêtes, 0 erreur, P95 6 ms; 20 utilisateurs, rampe de 5 s, 10 boucles. Mesure locale seulement. Résumé: `docs/performance/jmeter-statistics.json`.

## GitHub Actions et services non encore validés

Le run CI GitHub `51448126054` sur le commit `07ca394` est `Success`: jobs Python (Ruff, Black, Pytest) et frontend réussis. SonarQube est `skipped`, car `SONAR_HOST_URL` n’est pas défini. Capture réelle: `screenshots/github-ci-success.png`. Le workflow Azure CD est aussi sauté faute de configuration Azure.

Le compte a l’abonnement Azure for Students, mais la page de crédits affichait « No credit to display ». La capture est `screenshots/azure-credit-portal.png`. Aucune ressource Azure, base PostgreSQL, identité OIDC, analyse SonarQube distante, Prometheus ou Grafana n’a été déployée. Docker Desktop est installé mais son daemon ne tourne pas.

Le RAG ajouté est une recherche extractive protégée par les permissions des réunions. Le jeu RAGAS utilise seulement des exemples synthétiques; son évaluation requiert un évaluateur OpenAI et embeddings et n’a pas été exécutée (aucune clé/configuration fournie). Aucun résultat RAGAS n’est revendiqué.

L’évaluation RAGAS n’a pas été exécutée faute de variable `OPENAI_API_KEY`; aucun résultat n’est revendiqué. Les captures conservées sont uniquement celles des pages réellement observées.
