# AI-Powered Meeting Assistant — bilan d’exécution

## État

Le code est publié sur [`MarwaHarbal/AI-Metting-`](https://github.com/MarwaHarbal/AI-Metting-) (branche `main`). Le commit initial `525c4ac` a déclenché trois workflows : Continuous Training a réussi, le test/build frontend a réussi dans CI, et Azure CD a été sauté car les variables Azure ne sont pas configurées. Le job Python CI a échoué à la collecte (`ModuleNotFoundError` pour `backend` et `ml`); sa commande a été corrigée en `python -m pytest` et un nouveau run doit encore la valider.

## Résultats locaux

- Pytest: 11 tests réussis, couverture mesurée 71 %.
- Frontend: 2 tests et build Vite réussis.
- Ruff E/F/I et Black: conformes localement.
- Entraînement ML sur jeu synthétique: résumé F1 0,9655; actions/décisions macro F1 0,9434; actions F1 1,0; décisions F1 0,8571. Le run distant CT a réussi.
- JMeter contre le health check local: 200 requêtes, 0 échec, P95 6 ms. Ce résultat ne représente pas Azure.
- API locale: `/api/v1/health` et `/metrics` vérifiés HTTP 200.

## Limites à présenter

Aucun déploiement Azure ni URL publique n’existe encore. La base de production PostgreSQL, les paramètres Azure/OIDC et le secret GitHub ne sont pas créés. Ajouter une identité fédérée élargit l’accès de GitHub à Azure et doit être confirmé au moment de l’opération. PostgreSQL peut consommer le crédit étudiant; aucun coût n’a été engagé.

SonarQube distant n’a pas de serveur configuré. L’évaluation RAGAS n’a pas tourné faute d’évaluateur OpenAI configuré; les exemples sont synthétiques et le module ajouté est une recherche extractive protégée par les droits, sans génération LLM. MLflow a enregistré les exécutions, mais l’UI Windows n’a pas passé le smoke test. Docker Desktop étant arrêté, Prometheus/Grafana n’ont pas démarré. Aucune capture d’interface n’a été prise; ne pas en présenter de fausses.

## Démonstration orale suggérée

1. Présenter la recherche extractive, ses sources et le contrôle d’accès aux réunions.
2. Montrer les tests et le build local, puis les métriques de l’entraînement synthétique en précisant la taille et les limites du corpus.
3. Montrer le résultat JMeter local et expliquer que le service n’est pas encore publié.
4. Ouvrir l’onglet Actions GitHub et distinguer le CT réussi, le frontend réussi, le correctif CI en attente et le CD sauté.
5. Présenter les fichiers de pipeline Azure/OIDC et de monitoring comme configurations prêtes à compléter, pas comme des services actifs.

## Suite indispensable

Configurer et confirmer l’identité Azure OIDC, choisir le plan App Service et la base PostgreSQL après validation du coût affiché, ajouter les secrets/variables dans GitHub, puis vérifier le déploiement public et ses endpoints. Configurer un serveur SonarQube ou autoriser explicitement SonarCloud; fournir une clé d’évaluation RAGAS si une mesure LLM est souhaitée. Démarrer Docker pour tester Prometheus/Grafana. Ensuite ajouter les captures réelles et compiler la version PDF du rapport.
