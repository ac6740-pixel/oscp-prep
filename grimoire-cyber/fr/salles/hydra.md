---
titre: "Salle — Hydra"
type: salle
module: "Web"
langue: fr
themes: [20-web-enumeration, 15-crypto-cassage-mots-de-passe]
maj: 2026-10-01
---

# Salle — Hydra

> **Parcours :** Cyber Security 101 · **Module :** Web

## Objectif

Comprendre le test de robustesse d'authentification par dictionnaire avec Hydra, dans un cadre autorise.

## Notions clés

- Tester la resistance d'un service d'authentification a une liste de mots de passe
- Les modules selon le service (formulaire web, SSH, FTP)
- La difference entre un echec et un succes d'authentification dans la reponse

## Outils et commandes rencontrés

- `hydra` (modules `http-post-form`, `http-get`, `ssh`...)

## Le réflexe à retenir

> La contre-mesure cote defense : limiter les tentatives, verrouiller les comptes, imposer une authentification forte.

## Pour approfondir

- [[../themes/20-web-enumeration]] — l'enumeration et le brute-force
- [[../themes/15-crypto-cassage-mots-de-passe]] — la robustesse des mots de passe
