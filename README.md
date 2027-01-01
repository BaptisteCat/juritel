# Juritel

Application web de recherche dans un annuaire de juridictions françaises
(greffes, parquets, établissements pénitentiaires…).

- Recherche instantanée par ville, juridiction, service, numéro ou adresse mail
- Fiches par juridiction avec services classés par matière (civil, pénal, famille…)
- Notation des numéros (répond / ne répond pas) avec priorisation automatique
- Mode réorganisation (renommage, regroupements, glisser-déposer)
- Données stockées localement et synchronisées via Google Drive (scope `drive.file`)

**Aucune donnée n'est publiée dans ce dépôt** : le fichier de données reste dans
le Google Drive de l'utilisateur.

Tests : `python3 -m unittest discover tests`
