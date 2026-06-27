# Synchronisation du dépôt (mode d'emploi)

> Ce dépôt contient mon matériel d'étude cybersécurité (roadmap, suivi, grimoire).
> Il est privé et synchronisé entre mes machines via GitHub.

## Le dépôt

- URL : https://github.com/ac6740-pixel/oscp-prep
- Branche : main
- Privé : oui

## Installer le dépôt sur une nouvelle machine (ex : PC du boulot)

Dans le dossier où je veux le mettre, une seule fois :

    git clone https://github.com/ac6740-pixel/oscp-prep.git

La première fois, une fenêtre de connexion GitHub s'ouvre, je m'authentifie.

## Routine à chaque session (règle d'or anti-conflit)

1. AVANT de commencer, je récupère les dernières modifs :

    git pull

2. APRÈS avoir travaillé, j'enregistre et j'envoie :

    git add -A
    git commit -m "ce que j'ai fait aujourd'hui"
    git push

## La règle simple à retenir

- Toujours `git pull` en arrivant sur une machine.
- Toujours `git push` avant de quitter.
- Pendant une session avec Claude Code, l'agent s'occupe des commits et du push pour moi.

## En cas de message de "conflit"

Ne pas paniquer, ne rien forcer. Noter le message et demander à Claude de m'aider à résoudre.
