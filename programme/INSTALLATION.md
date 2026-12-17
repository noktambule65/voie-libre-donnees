# Installation sur alwaysdata (offre gratuite)

Tout se fait depuis le navigateur du téléphone. Le dépôt doit être **public** (le programme est récupéré sans clé).

## 1. Clé d'accès GitHub (pour publier, et seulement ce dépôt)

GitHub › Settings › Developer settings › Personal access tokens › **Fine-grained tokens** › Generate new token :
- Repository access : *Only select repositories* › `voie-libre-donnees`
- Permissions › Repository permissions › **Contents : Read and write**
- Expiration : la plus longue proposée (penser à la renouveler)

La clé ne doit jamais être envoyée à personne ni écrite dans le dépôt.

## 2. Variable d'environnement sur alwaysdata

Administration alwaysdata › **Environnement** › Variables d'environnement : `VLD_JETON` = la clé copiée à l'étape 1.

## 3. Tâches planifiées (Avancé › Tâches planifiées)

Relevé des voies, **toutes les 30 minutes** :

    cd $HOME && (test -d vld || git clone -q --depth 1 https://github.com/noktambule65/voie-libre-donnees.git vld) && python3 vld/programme/releve.py

Préparation et publication, **chaque jour à 04:10** (met aussi le programme à jour) :

    cd $HOME && (test -d vld || git clone -q --depth 1 https://github.com/noktambule65/voie-libre-donnees.git vld) && git -C vld pull -q --ff-only && python3 vld/programme/nuit.py

Adresse mail pour les erreurs : celle du compte. Le relevé ne prévient qu'après 4 échecs de suite (2 heures).

## Où regarder

- Journal : `$HOME/voie-libre-donnees-etat/journal.txt` ; journaux des tâches : `$HOME/admin/logs/jobs/`.
- Résultat publié : branche `pages` du dépôt, et la page de contrôle sur GitHub Pages.
