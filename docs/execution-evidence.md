# Éléments d’exécution observés

## Vérifications locales

- Frontend: `npm test` — 2 tests réussis; `npm run build` réussi.
- Backend/ML: `pytest` — 11 tests réussis; couverture globale mesurée: 71 %.
- Ruff: vérification E/F/I réussie. Black: 18 fichiers vérifiés conformes.
- Entraînement réel via `python -m ml.train` sur le corpus synthétique intégré (64 réunions train, 12 validation, 16 test; 448/72/112 phrases). Résultats test: résumé F1 0,9655; actions/décisions macro F1 0,9434; actions F1 1,0; décisions F1 0,8571.
- Deux exécutions MLflow ont été enregistrées localement avec paramètres, métriques, rapport et modèle JSON. L’interface MLflow n’a pas répondu au smoke test sous Windows (erreur des workers); les exécutions restent consultables depuis `mlflow.db` local.
- API locale: `/api/v1/health` et `/metrics` HTTP 200. Le frontend compilé est servi depuis l’application FastAPI.
- JMeter 5.6.3: 200 requêtes, 0 erreur, P95 6 ms; 20 utilisateurs, rampe de 5 s, 10 boucles. Mesure locale seulement. Résumé: `docs/performance/jmeter-statistics.json`.

## Services non encore validés

Le dépôt `MarwaHarbal/AI-Metting-` est existant, public et vide. Aucun push/workflow distant n’a encore été vérifié. Aucune ressource Azure, base PostgreSQL, identité OIDC, analyse SonarQube distante, Prometheus ou Grafana n’a été déployée. Docker Desktop n’était pas démarré.

Le RAG ajouté est une recherche extractive protégée par les permissions des réunions. Le jeu RAGAS utilise seulement des exemples synthétiques; son évaluation requiert un évaluateur OpenAI et embeddings et n’a pas été exécutée (aucune clé/configuration fournie). Aucun résultat RAGAS n’est revendiqué.

Aucun secret, `.env`, base locale, audio privé ou capture d’écran des interfaces n’est inclus dans le dépôt. Le rapport et le résumé final distingueront les résultats obtenus des étapes bloquées.
