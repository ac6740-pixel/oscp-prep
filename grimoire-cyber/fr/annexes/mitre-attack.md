---
titre: "Annexe — MITRE ATT&CK, MBC et MAEC"
theme: "Annexe / Référence"
langue: fr
tags: [annexe, mitre, attack, mbc, maec, classification, tactiques, techniques]
maj: 2026-09-20
---

# Annexe — MITRE ATT&CK, MBC et MAEC

Les trois référentiels de classification qu'on croise en analyse de menace et de malware, et comment
les distinguer. Référence transversale pour les chapitres [[../themes/22-defense-soc]] et
[[../themes/28-malware-analyse-statique]].

---

## Vue d'ensemble

| Référentiel | Décrit… | Question |
|---|---|---|
| **ATT&CK** | L'attaquant **humain** | Quel est son plan d'attaque ? |
| **MBC** | Le **programme** malveillant | De quoi ce binaire est-il capable ? |
| **MAEC** | La **famille** du malware | À quelle catégorie appartient-il ? |

> **Analogie du braquage.** **ATT&CK** = le plan du gang (repérage, neutralisation des caméras, fuite).
> **MBC** = les capacités de la perceuse (perce 4 cm d'acier, silencieuse). **MAEC** = « c'est une
> perceuse à percussion ».

---

## MITRE ATT&CK

*Adversarial Tactics, Techniques, and Common Knowledge.*

### Hiérarchie

```
TACTIQUE      le POURQUOI — l'objectif de l'attaquant
    └── TECHNIQUE      le COMMENT — la méthode employée
            └── SOUS-TECHNIQUE      le COMMENT PRÉCIS — la variante
```

Format d'identifiant : `T1027` (technique), `T1027.005` (sous-technique).

### Les 14 tactiques Enterprise (ordre d'une intrusion)

| # | Tactique | Objectif | Chapitre du grimoire |
|---|---|---|---|
| 1 | Reconnaissance | Collecter des infos sur la cible | 09, 20 |
| 2 | Resource Development | Préparer l'infrastructure | — |
| 3 | Initial Access | Entrer dans le réseau | 10, 18, 21 |
| 4 | Execution | Faire tourner du code | 05, 10 |
| 5 | Persistence | Rester après un redémarrage | 02, 04 |
| 6 | Privilege Escalation | Obtenir plus de droits | 03, 04 |
| 7 | Defense Evasion | Ne pas se faire détecter | 05, 28 |
| 8 | Credential Access | Voler des identifiants | 04, 15 |
| 9 | Discovery | Explorer l'environnement | 01, 05 |
| 10 | Lateral Movement | Se propager | 04, 07 |
| 11 | Collection | Rassembler les données à voler | — |
| 12 | Command and Control | Communiquer avec le C2 | 10 |
| 13 | Exfiltration | Sortir les données | 06, 11 |
| 14 | Impact | Détruire, chiffrer, saboter | 31 |

### Techniques fréquentes

| ID | Nom | Signification |
|---|---|---|
| T1027 | Obfuscated Files or Information | Code/fichiers brouillés |
| T1053.005 | Scheduled Task | Persistance via `schtasks` (chapitre 04) |
| T1055 | Process Injection | Injecter du code dans un autre processus |
| T1059.001 | PowerShell | Interpréteur (chapitre 05) |
| T1078 | Valid Accounts | Comptes légitimes détournés |
| T1083 | File and Directory Discovery | Énumération de fichiers |
| T1110 | Brute Force | Force brute (chapitre 15) |
| T1210 | Exploitation of Remote Services | EternalBlue (chapitre 31) |
| T1550.002 | Pass-the-Hash | Rejeu de hachage (chapitre 04) |

**Living off the Land (LOTL)** — utiliser les outils légitimes déjà présents (PowerShell, `certutil`)
plutôt que d'apporter les siens (chapitres 02, 05).

---

## MBC — Malware Behavior Catalogue

Décrit ce que fait **le programme** lui-même, ligne de code par ligne de code.

### Hiérarchie

```
OBJECTIVE      l'objectif poursuivi
    └── BEHAVIOR      le comportement adopté
            └── METHOD      la méthode précise
```

### Le système de préfixes

| Préfixe | Signification | Nature |
|---|---|---|
| **B**xxxx | **B**ehavior | Haut niveau, spécifiquement malveillant |
| **C**xxxx | Mi**c**ro-behavior | Bas niveau, pas forcément malveillant |
| **E**xxxx | **E**nterprise ATT&CK | `E1027` **est** `T1027` (renvoi direct) |

> Le `.m` (ex. `E1027.m02`) signale une **method propre à MBC**, absente d'ATT&CK.

### Objectives exclusifs à MBC

- **Anti-Behavioral Analysis** : empêcher l'analyse **dynamique** (détection de VM, débogueur).
- **Anti-Static Analysis** : empêcher l'analyse **statique** (stack strings, obfuscation).

Ces deux-là sont propres à MBC car ATT&CK décrit ce que fait l'attaquant **dans le réseau**, pas ce que
fait le malware **pour échapper au laboratoire** (chapitre 28).

### Comportements courants

| ID | Behavior | Signification |
|---|---|---|
| B0009 | Lab Machine Detection | Détecte les environnements virtuels |
| B0032.017 | Stack Strings | Chaînes construites sur la pile (échappe à `strings`) |
| C0002 | HTTP Communication | Contacter le C2 |
| C0007 | Allocate Memory | Souvent lié au dépaquetage |
| C0017 | Create Process | Via process hollowing (chapitre 04) |
| C0026.001/.002 | Encode Data (Base64 / XOR) | Obfuscation (chapitre 12) |

---

## MAEC — Malware Attribute Enumeration and Characterization

Prononcé « mike ». Répond à : **à quelle famille appartient ce malware ?**

| Valeur | Rôle | Analogie |
|---|---|---|
| **launcher** | Déclenche des actions malveillantes | Le pied-de-biche |
| **downloader** | Récupère du contenu depuis Internet | Le coursier |

**Dropper vs downloader** : le dropper contient le malware **à l'intérieur** (hors ligne) ; le
downloader le récupère **sur Internet** (plus petit, moins détectable).

---

## CVSS — scores de référence

**CVSS** = *Common Vulnerability Scoring System*, échelle 0–10 (chapitre 27).

| CVSS v3 | Gravité |
|---|---|
| 0.1 – 3.9 | Faible |
| 4.0 – 6.9 | Moyenne |
| 7.0 – 8.9 | Élevée |
| 9.0 – 10.0 | Critique |

| Vulnérabilité | CVE | CVSS v3 | Vecteur |
|---|---|---|---|
| EternalBlue | CVE-2017-0144 | 8.1 | SMBv1, port 445 |
| Log4Shell | CVE-2021-44228 | **10.0** | Tout champ journalisé par Log4j |

---

## Voir aussi

- [[../themes/22-defense-soc]] — ATT&CK comme langage commun de la menace
- [[../themes/28-malware-analyse-statique]] — CAPA rapporte en ATT&CK/MBC/MAEC
- [[../themes/31-exploits-notables]] — EternalBlue, Log4Shell (CVE/CVSS)
