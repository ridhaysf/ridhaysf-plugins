# ridhaysf-plugins

Plugins et skills de ridhaysf, synchronisés chaque jour depuis
https://github.com/majedphotos/majed-plugins (même structure de dossiers).

- Le workflow `.github/workflows/sync-upstream.yml` vérifie chaque jour à 06:00 UTC (07:00 à Tunis)
  s'il y a des nouveautés, les importe, puis remet les noms à jour avec `.github/scripts/rebrand.py`.
  S'il n'y a rien de nouveau, il ne fait rien. Lancement manuel : onglet **Actions** > *Sync* > **Run workflow**.
- Les fichiers `LICENSE` d'origine (MIT, © Majed Alzaabi) sont conservés tels quels : la licence MIT l'exige.
- `majed-video`, `majed-davinci` et `prayer-widgets` restent hébergés dans les dépôts d'origine et sont référencés par URL.
