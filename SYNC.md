# Copie synchronisée de majedphotos/majed-plugins

Ce dépôt est une copie de https://github.com/majedphotos/majed-plugins (licence MIT, © Majed Alzaabi),
avec la même structure de dossiers.

Le workflow `.github/workflows/sync-upstream.yml` vérifie chaque jour à 06:00 UTC s'il y a de
nouveaux commits dans le dépôt d'origine et les fusionne ici. S'il n'y a rien de nouveau, il ne fait rien.
Pour lancer une vérification à la main : onglet **Actions** > *Sync majed-plugins* > **Run workflow**.

Les plugins `majed-video`, `majed-davinci` et `prayer-widgets` sont hébergés dans leurs propres dépôts
et restent référencés par URL dans `.claude-plugin/marketplace.json`, comme à l'origine.
