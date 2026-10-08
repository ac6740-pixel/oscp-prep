---
titre: "Salle — Linux Fundamentals Part 3"
type: salle
module: "Linux"
langue: fr
themes: [02-linux-utilisateurs-processus, 01-linux-ligne-de-commande, 25-logs-et-siem]
maj: 2026-10-01
---

# Salle — Linux Fundamentals Part 3

> **Parcours :** Cyber Security 101 · **Module :** Linux

## Objectif

Devenir autonome sur un système Linux : éditer, transférer, gérer les processus, automatiser, installer des paquets et lire les journaux.

## Notions clés

- Les éditeurs en terminal (`nano`, `vim`)
- Transférer des fichiers (`wget`, `scp`, serveur HTTP Python)
- Les processus et leur gestion (`ps`, `top`, `kill`, `systemctl`)
- L'automatisation avec `cron`
- La gestion des paquets (`apt`) et les journaux dans `/var/log`

## Outils et commandes rencontrés

- `nano`, `wget`, `scp`, `python3 -m http.server`
- `ps aux`, `top`, `kill`, `systemctl`, `crontab -e`, `apt`

## Le réflexe à retenir

> Les journaux de `/var/log` racontent ce qui s'est passé : c'est la première lecture d'un défenseur.

## Pour approfondir

- [[../themes/02-linux-utilisateurs-processus]] — processus, services, cron
- [[../themes/01-linux-ligne-de-commande]] — commandes du quotidien
- [[../themes/25-logs-et-siem]] — les journaux
