# ridhaysf-plugins

Plugins et skills de ridhaysf, vérifiés et mis à jour automatiquement chaque jour.

- Le workflow `.github/workflows/sync-upstream.yml` tourne chaque jour à 06:00 UTC (07:00 à Tunis).
  S'il y a des nouveautés dans le dépôt source, il les importe et applique `.github/scripts/rebrand.py`
  pour que tout reste au nom de ridhaysf. Sinon il ne fait rien.
  Lancement manuel : onglet **Actions** > *Sync* > **Run workflow**.
- Les fichiers `LICENSE` (MIT) sont conservés tels quels, comme l'exige la licence.
