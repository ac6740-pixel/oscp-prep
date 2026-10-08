---
titre: "Salle — Tcpdump: The Basics"
type: salle
module: "Réseau"
langue: fr
themes: [08-reseau-analyse-trafic]
maj: 2026-10-01
---

# Salle — Tcpdump: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Réseau

## Objectif

Capturer et filtrer du trafic en ligne de commande avec tcpdump.

## Notions clés

- Choisir l'interface, enregistrer (`-w`) et relire (`-r`) une capture
- Les filtres : hôte, port, protocole, direction
- Combiner les filtres avec `and`, `or`, `not`
- Les filtres avancés sur les indicateurs TCP
- Les options d'affichage (sans résolution de noms, contenu en ASCII ou en hexadécimal)

## Outils et commandes rencontrés

- `tcpdump -i`, `-w`, `-r`, `-n`, `-c`, `-A`, `-X`

## Le réflexe à retenir

> Capturer d'abord dans un fichier, analyser ensuite : on ne peut pas revenir en arrière sur un trafic non enregistré.

## Pour approfondir

- [[../themes/08-reseau-analyse-trafic]] — tcpdump en détail
