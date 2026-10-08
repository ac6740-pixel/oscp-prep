---
titre: "Salle — Firewall Fundamentals"
type: salle
module: "Solutions de securite / Defense"
langue: fr
themes: [26-defense-pare-feu-ids]
maj: 2026-10-01
---

# Salle — Firewall Fundamentals

> **Parcours :** Cyber Security 101 · **Module :** Solutions de securite / Defense

## Objectif

Comprendre les pare-feu : types, regles et configuration.

## Notions clés

- Les 4 types et leur couche OSI : **stateless**, **stateful** (L3/L4), **proxy** (L7), **NGFW** (L3-L7)
- Les composants d'une regle (source, destination, port, protocole, action, direction)
- Les actions : autoriser, refuser, transferer
- Le pare-feu Windows Defender et le pare-feu Linux (`ufw`, iptables/nftables)

## Outils et commandes rencontrés

- `ufw status/enable/deny 22/tcp`, Pare-feu Windows Defender

## Le réflexe à retenir

> Stateful vs stateless : le premier suit l'etat des connexions, le second traite chaque paquet isolement.

## Pour approfondir

- [[../themes/26-defense-pare-feu-ids]] — pare-feu et IDS
