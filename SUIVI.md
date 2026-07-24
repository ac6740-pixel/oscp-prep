# Suivi Cybersécurité - Abdoulaye

> Où j'en suis, au jour le jour. Document vivant.
> Objectif : OSCP en 12 mois (exam visé mai-juin 2027). Rythme cible : 11-12h/semaine.
> La destination et les phases sont dans ROADMAP.md. Mis à jour à chaque session.

---

## Prochaine action (à faire à la prochaine session)

- [ ] **Terminer le module Networking** : Secure Protocols fait, tu es sur **Wireshark: The Basics**. Finis-le, puis les rooms réseau restantes, ensuite la suite du path (Cryptography / Web selon l'ordre affiché).
- [ ] Continuer à nourrir le GRIMOIRE.md à chaque nouvelle commande / concept

> Cette section indique TOUJOURS la prochaine chose concrète à faire. On la met à jour ensemble en fin de session.

---

## Phase en cours : Phase 0 - Fondations (Cyber Security 101)

**Cible : Mois 1-2 | Jalon : SEC1 | Statut : en cours**

| Module / Room | Statut | Date | Notes |
|---|---|---|---|
| Intro (offensive / defensive security) | fait | fin juin 2026 | Offensive + Defensive Security Intro (théorie + pratique) |
| Search Skills | fait | fin juin 2026 | Recherche efficace d'informations |
| Linux Fundamentals Part 1-2-3 | fait | 2026-07-01 | Navigation, find/grep, opérateurs, processus, services |
| Windows Fundamentals Part 1-2-3 | fait | 2026-07-09 | GUI, NTFS, System32, comptes, UAC, outils système, cmd |
| Active Directory Basics | fait | 2026-07-09 | Domaine, DC, OU, groupes, GPO, comptes de domaine, délégation, RDP |
| Command Line (module 4 : Windows CMD, PowerShell, shells Linux) | fait | 2026-07-23 | cmd approfondi, PowerShell (cmdlets, objets, pipe), shells Linux |
| Networking (module 5) | en cours | 2026-07-24 | Concepts, Essentials, Core Protocols, Secure Protocols faits. Wireshark: The Basics en cours |
| Cloud Security Fundamentals | fait | 2026-07-23 | Modèles de service (IaaS/PaaS/SaaS), IAM, stockage/exposition, réseau cloud, compute, responsabilité partagée |
| Cryptography (bases, hashing, John) | a faire | | |
| Web (fonctionnement, bases appli web, SQL) | a faire | | |
| Solutions de sécurité (firewall, IDS...) | a faire | | |
| **Examen SEC1** | a faire | | Jalon de fin de Phase 0 |

> Statuts : "a faire" / "en cours" / "fait". Aligne la liste sur ce que TON interface TryHackMe affiche.

---

## Suivi hebdomadaire des heures (le coeur de l'engagement)

> Cible : 11-12h/semaine. Note les heures RÉELLES, même quand c'est peu.
> L'honnêteté ici, c'est ce qui permet d'ajuster avant de dérailler.

| Semaine | Cible | Fait | Ce qui a été fait / blocages |
|---|---|---|---|
| S1 (fin juin - début juil. 2026) | 11h | ~4,5h | Intros + Search Skills + Linux Fundamentals 1-3 |
| S2 (6 au 12 juil. 2026) | 11h | ~12h | Module Windows and AD Fundamentals (Windows Fund 1-2-3 + AD Basics). Module très dur, nombreuses galères RDP. Cible atteinte |
| S3 (13 au 19 juil. 2026) | 11h | ~13h | Module Command Line (cmd, PowerShell, shells Linux) + début Networking |
| S4 (20 au 26 juil. 2026, en cours) | 11h | ~12h | Networking : Concepts, Essentials, Core Protocols, puis Secure Protocols |

---

## Compétences acquises

> On remplit au fur et à mesure. Voir la liste grandir, ça motive.

- Distinguer sécurité offensive / défensive, red team / blue team
- Rechercher efficacement de l'information (Search Skills)
- Naviguer et lire dans un système Linux en ligne de commande
- Chercher des fichiers (`find`) et du texte (`grep`), redirections et opérateurs du shell
- Manipuler et transférer des fichiers (wget, scp, python3 -m http.server), se connecter en SSH
- Observer et gérer les processus Linux (ps, top, kill)
- Administrer un système Windows (comptes, services, registre, outils .msc, cmd)
- Comprendre l'UAC et les permissions Windows (NTFS)
- Se connecter en RDP à une machine Windows (Remmina, xfreerdp)
- Comprendre les fondamentaux d'Active Directory (domaine, DC, OU, groupes, GPO, délégation)
- Distinguer comptes de domaine et comptes locaux (DOMAINE\user)
- Utiliser la ligne de commande Windows (cmd) et PowerShell (cmdlets, objets, pipe)
- Comprendre les fondamentaux réseau (modèle OSI, TCP/UDP, IP et MAC)
- Connaître les protocoles et leurs ports (HTTP/80, SSH/22, HTTPS/443, RDP/3389, SMB/445...)
- Distinguer protocoles en clair et sécurisés (TLS/SSL), notions DHCP/ARP/NAT/DNS
- Comprendre les fondamentaux du cloud (modèles IaaS/PaaS/SaaS, IAM, responsabilité partagée, buckets et exposition des données)
- Diagnostiquer une connexion réseau (nmap sur le port) avant de blâmer les identifiants

---

## Journal / décisions

| Date | Note |
|---|---|
| 2026-07-24 | Session Jarvis (Yanfil) sur le PC du boulot : module Networking, Secure Protocols terminé (déchiffrement TLS réussi dans Wireshark), Wireshark: The Basics entamé. Resynchronisation des deux machines (merge puis fast-forward). |
| 2026-07-23 | Modules Command Line (4) et Cloud Security Fundamentals terminés, Networking (5) bien avancé (Secure Protocols en cours), ~20-30h. Grimoire enrichi (sections Command Line, Networking, Cloud). |
| 2026-07-09 | Module Windows and AD Fundamentals terminé (Windows Fund 1-2-3 + AD Basics), ~10-15h. Module très dur, galères RDP surmontées. Grimoire enrichi (sections Windows + Active Directory). |
| 2026-07-01 | Linux Fundamentals 1-3 terminés. Grimoire enrichi (Linux + angle cyber + méthodes de flags). |
| fin juin 2026 | Système de sync GitHub privé en place (oscp-prep), travail sur 2 machines. |
| fin juin 2026 | Engagement pris : OSCP en 12 mois, rythme cible 11-12h/sem. Roadmap en 4 phases. |
