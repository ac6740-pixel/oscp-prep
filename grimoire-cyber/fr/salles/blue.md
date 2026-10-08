---
titre: "Salle — Blue"
type: salle
module: "Exploitation"
langue: fr
themes: [31-exploits-notables, 04-windows-fondamentaux, 26-defense-pare-feu-ids]
maj: 2026-10-01
---

# Salle — Blue

> **Parcours :** Cyber Security 101 · **Module :** Exploitation

## Objectif

Derouler de bout en bout, sur une machine volontairement vulnerable, l'exploitation de la faille MS17-010 (EternalBlue), pour en tirer la lecon defensive.

## Notions clés

- Reconnaissance avec Nmap et son script de detection de vulnerabilite
- La faille **MS17-010** dans SMBv1 (port 445)
- La post-exploitation : stabiliser, enumerer, extraire des empreintes
- La lecon : un correctif existant mais non applique (n-day) est la cause reelle

## Outils et commandes rencontrés

- `nmap --script smb-vuln-ms17-010`, Metasploit, Meterpreter

## Le réflexe à retenir

> EternalBlue frappe encore des machines non corrigees des annees apres : le patch existait deux mois avant WannaCry. La gestion des correctifs est vitale.

## Pour approfondir

- [[../themes/31-exploits-notables]] — EternalBlue en detail
- [[../themes/04-windows-fondamentaux]] — SMB, SYSTEM, NTLM
- [[../themes/26-defense-pare-feu-ids]] — detecter l'attaque
