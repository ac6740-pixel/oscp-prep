---
titre: "Salle — TShark Challenge I: Teamwork"
type: salle
module: "Réseau"
langue: fr
themes: [08-reseau-analyse-trafic]
maj: 2026-10-01
---

# Salle — TShark Challenge I: Teamwork

> **Parcours :** Cyber Security 101 · **Module :** Réseau

## Objectif

Mettre en pratique l'analyse de trafic en ligne de commande avec TShark, la version terminal de Wireshark, sur un cas d'enquête.

## Notions clés

- Lire un fichier de capture en ligne de commande
- Appliquer des filtres d'affichage comme dans Wireshark
- Extraire seulement certains champs (domaines, adresses, identifiants)
- Repérer un domaine suspect et le vérifier auprès d'une source de réputation

## Outils et commandes rencontrés

- `tshark -r capture.pcap -Y "filtre"`
- `-T fields -e champ`

## Le réflexe à retenir

> TShark, c'est Wireshark sans interface : mêmes filtres, mais scriptable et adapté aux grosses captures.

## Pour approfondir

- [[../themes/08-reseau-analyse-trafic]] — tshark et l'analyse de trafic
