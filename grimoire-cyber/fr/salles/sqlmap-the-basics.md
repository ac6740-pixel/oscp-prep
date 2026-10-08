---
titre: "Salle — SQLMap: The Basics"
type: salle
module: "Web"
langue: fr
themes: [18-web-sql-injection, 20-web-enumeration]
maj: 2026-10-01
---

# Salle — SQLMap: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Web

## Objectif

Comprendre la detection et l'exploitation automatisees d'injections SQL avec SQLMap, dans un cadre autorise.

## Notions clés

- Ce qu'est une injection SQL et son impact
- L'automatisation de la detection et de l'extraction
- Rejouer une requete capturee (depuis Burp) pour tester un parametre precis
- La contre-mesure fondamentale : les **requetes preparees**

## Outils et commandes rencontrés

- `sqlmap -u`, `-r requete.txt`, `-p parametre`, `--batch`, `--dump`

## Le réflexe à retenir

> La defense definitive contre l'injection SQL, ce sont les requetes preparees : la donnee n'est jamais melangee au code.

## Pour approfondir

- [[../themes/18-web-sql-injection]] — injection SQL et requetes preparees
- [[../themes/20-web-enumeration]] — l'enumeration
