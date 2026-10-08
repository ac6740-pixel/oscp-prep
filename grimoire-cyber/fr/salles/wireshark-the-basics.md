---
titre: "Salle — Wireshark: The Basics"
type: salle
module: "Réseau"
langue: fr
themes: [08-reseau-analyse-trafic]
maj: 2026-10-01
---

# Salle — Wireshark: The Basics

> **Parcours :** Cyber Security 101 · **Module :** Réseau

## Objectif

Prendre en main Wireshark pour lire et analyser une capture de trafic.

## Notions clés

- L'interface : liste des paquets, détails, octets
- La dissection d'un paquet couche par couche
- Naviguer : aller à un paquet, rechercher, marquer, commenter
- Exporter des objets transférés (HTTP, SMB…)
- Filtres de capture vs **filtres d'affichage**
- Suivre un flux (*Follow Stream*) et l'Expert Info

## Outils et commandes rencontrés

- Filtres d'affichage : `ip.addr ==`, `tcp.port ==`, `http`, `dns`

## Le réflexe à retenir

> Wireshark ne décide rien : il montre, c'est l'analyste qui comprend. La connaissance des protocoles fait tout.

## Pour approfondir

- [[../themes/08-reseau-analyse-trafic]] — l'analyse de trafic
