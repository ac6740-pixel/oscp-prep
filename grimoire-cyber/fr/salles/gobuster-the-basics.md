---
titre: "Salle — Gobuster: The Basics"
type: salle
module: "Web"
langue: fr
themes: [20-web-enumeration]
maj: 2026-10-01
---

# Salle — Gobuster: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Web

## Objectif

Decouvrir du contenu web non reference par force brute de dictionnaire avec Gobuster.

## Notions clés

- Enumeration de repertoires et fichiers caches
- Enumeration de sous-domaines et de *virtual hosts*
- Le role de la **liste de mots** (*wordlist*)
- Filtrer par extensions et par codes de reponse

## Outils et commandes rencontrés

- `gobuster dir`, `gobuster dns`, `gobuster vhost` (`-w`, `-x`, `-b`)

## Le réflexe à retenir

> Gobuster decouvre du contenu, il ne casse pas de mots de passe : pour les mots de passe, Hydra (en ligne) ou John (hors ligne).

## Pour approfondir

- [[../themes/20-web-enumeration]] — l'enumeration web
