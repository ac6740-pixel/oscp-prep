---
title: "Appendix — MITRE ATT&CK, MBC and MAEC"
theme: "Appendix / Reference"
language: en
tags: [appendix, mitre, attack, mbc, maec, classification, tactics, techniques]
updated: 2026-09-20
---

# Appendix — MITRE ATT&CK, MBC and MAEC

The three classification frameworks you meet in threat and malware analysis, and how to tell them apart.
A cross-cutting reference for chapters [[../themes/22-defensive-soc]] and
[[../themes/28-malware-static-analysis]].

---

## Overview

| Framework | Describes… | Question |
|---|---|---|
| **ATT&CK** | The **human** attacker | What is their attack plan? |
| **MBC** | The malicious **program** | What is this binary capable of? |
| **MAEC** | The malware **family** | Which category does it belong to? |

> **The heist analogy.** **ATT&CK** = the gang's plan (scouting, disabling the cameras, escape). **MBC**
> = the drill's capabilities (drills 4 cm of steel, silent). **MAEC** = "it's a hammer drill".

---

## MITRE ATT&CK

*Adversarial Tactics, Techniques, and Common Knowledge.*

### Hierarchy

```
TACTIC        the WHY — the attacker's objective
    └── TECHNIQUE      the HOW — the method used
            └── SUB-TECHNIQUE      the PRECISE HOW — the variant
```

Identifier format: `T1027` (technique), `T1027.005` (sub-technique).

### The 14 Enterprise tactics (order of an intrusion)

| # | Tactic | Objective | Grimoire chapter |
|---|---|---|---|
| 1 | Reconnaissance | Gather info on the target | 09, 20 |
| 2 | Resource Development | Prepare the infrastructure | — |
| 3 | Initial Access | Enter the network | 10, 18, 21 |
| 4 | Execution | Run code | 05, 10 |
| 5 | Persistence | Stay after a reboot | 02, 04 |
| 6 | Privilege Escalation | Gain more rights | 03, 04 |
| 7 | Defense Evasion | Avoid detection | 05, 28 |
| 8 | Credential Access | Steal credentials | 04, 15 |
| 9 | Discovery | Explore the environment | 01, 05 |
| 10 | Lateral Movement | Spread | 04, 07 |
| 11 | Collection | Gather the data to steal | — |
| 12 | Command and Control | Communicate with the C2 | 10 |
| 13 | Exfiltration | Get the data out | 06, 11 |
| 14 | Impact | Destroy, encrypt, sabotage | 31 |

### Frequent techniques

| ID | Name | Meaning |
|---|---|---|
| T1027 | Obfuscated Files or Information | Scrambled code/files |
| T1053.005 | Scheduled Task | Persistence via `schtasks` (chapter 04) |
| T1055 | Process Injection | Injecting code into another process |
| T1059.001 | PowerShell | Interpreter (chapter 05) |
| T1078 | Valid Accounts | Abused legitimate accounts |
| T1083 | File and Directory Discovery | File enumeration |
| T1110 | Brute Force | Brute force (chapter 15) |
| T1210 | Exploitation of Remote Services | EternalBlue (chapter 31) |
| T1550.002 | Pass-the-Hash | Hash replay (chapter 04) |

**Living off the Land (LOTL)** — using the legitimate tools already present (PowerShell, `certutil`)
rather than bringing your own (chapters 02, 05).

---

## MBC — Malware Behavior Catalogue

Describes what **the program** itself does, line of code by line of code.

### Hierarchy

```
OBJECTIVE      the objective pursued
    └── BEHAVIOR      the behaviour adopted
            └── METHOD      the precise method
```

### The prefix system

| Prefix | Meaning | Nature |
|---|---|---|
| **B**xxxx | **B**ehavior | High level, specifically malicious |
| **C**xxxx | Mi**c**ro-behavior | Low level, not necessarily malicious |
| **E**xxxx | **E**nterprise ATT&CK | `E1027` **is** `T1027` (direct cross-reference) |

> The `.m` (e.g. `E1027.m02`) marks a **method specific to MBC**, absent from ATT&CK.

### Objectives exclusive to MBC

- **Anti-Behavioral Analysis**: prevent **dynamic** analysis (VM detection, debugger).
- **Anti-Static Analysis**: prevent **static** analysis (stack strings, obfuscation).

These two are specific to MBC because ATT&CK describes what the attacker does **in the network**, not
what the malware does **to escape the lab** (chapter 28).

### Common behaviours

| ID | Behavior | Meaning |
|---|---|---|
| B0009 | Lab Machine Detection | Detects virtual environments |
| B0032.017 | Stack Strings | Strings built on the stack (evades `strings`) |
| C0002 | HTTP Communication | Contact the C2 |
| C0007 | Allocate Memory | Often linked to unpacking |
| C0017 | Create Process | Via process hollowing (chapter 04) |
| C0026.001/.002 | Encode Data (Base64 / XOR) | Obfuscation (chapter 12) |

---

## MAEC — Malware Attribute Enumeration and Characterization

Pronounced "mike". Answers: **which family does this malware belong to?**

| Value | Role | Analogy |
|---|---|---|
| **launcher** | Triggers malicious actions | The crowbar |
| **downloader** | Fetches content from the Internet | The courier |

**Dropper vs downloader**: the dropper contains the malware **inside** (offline); the downloader fetches
it **from the Internet** (smaller, less detectable).

---

## CVSS — reference scores

**CVSS** = *Common Vulnerability Scoring System*, 0–10 scale (chapter 27).

| CVSS v3 | Severity |
|---|---|
| 0.1 – 3.9 | Low |
| 4.0 – 6.9 | Medium |
| 7.0 – 8.9 | High |
| 9.0 – 10.0 | Critical |

| Vulnerability | CVE | CVSS v3 | Vector |
|---|---|---|---|
| EternalBlue | CVE-2017-0144 | 8.1 | SMBv1, port 445 |
| Log4Shell | CVE-2021-44228 | **10.0** | Any field logged by Log4j |

---

## See also

- [[../themes/22-defensive-soc]] — ATT&CK as the common language of threat
- [[../themes/28-malware-static-analysis]] — CAPA reports in ATT&CK/MBC/MAEC
- [[../themes/31-notable-exploits]] — EternalBlue, Log4Shell (CVE/CVSS)
