# Suivi Cybersécurité - Abdoulaye

> Où j'en suis, au jour le jour. Document vivant.
> **Objectif : sécurité des applications d'IA. Parcours sur 24 mois, première certification visée : CPTS (déc. 2027 - fév. 2028).**
> Rythme cible : 11-12h/semaine. La destination et les étapes sont dans ROADMAP.md. Mis à jour à chaque session.

---

## Prochaine action (à faire à la prochaine session)

- [x] ✅ **Cyber Security 101 TERMINÉ (21 sept. 2026) → jalon SEC1 obtenu, Étape 1 (Fondations) bouclée.** Tous les modules faits, y compris module 11 (Solutions de sécurité : SIEM, firewall, IDS/Snort, scan de vulns).
- [ ] **Étape 2 lancée : parcours "Jr Penetration Tester" sur TryHackMe.** Faire les rooms à ton rythme, en anglais autant que possible (objectif remote). C'est la suite directe de la roadmap.
- [ ] **Réflexe crédits : parquer les questions.** Tenir un fichier `questions.txt` (nom de la room + la question) pour tout blocage, et traiter en LOT quand les crédits Claude sont dispo, au lieu de demander au fil de l'eau.
- [ ] **Nouvelle bibliothèque de référence intégrée : `grimoire-cyber/`** (31 thèmes FR **et** EN + annexes MITRE/ports/Snort, ~114k mots). Point d'entrée `grimoire-cyber/fr/INDEX.md`. Complémentaire de GRIMOIRE.md (carnet perso). À utiliser en Ctrl+F pendant les rooms.
- [ ] **Python : les bases sont acquises** (room Python Basics terminée). L'heure hebdomadaire passe à la **pratique** : réécrire `shipping.py` et `bitcoin.py` de mémoire, puis un script qui lit un fichier et filtre les lignes. Objectif : 30 lignes, seul, sans aide. Voir "À faire ensuite" de GRIMOIRE-PYTHON.md
- [ ] Continuer à nourrir **GRIMOIRE.md** (galères perso) et **GRIMOIRE-PYTHON.md** (code) à chaque nouveauté

> Cette section indique TOUJOURS la prochaine chose concrète à faire. On la met à jour ensemble en fin de session.

---

## Étape 1 - Fondations (Cyber Security 101) — ✅ TERMINÉE

**Réalisé : juillet à septembre 2026 | Jalon SEC1 : ✅ obtenu (21 sept. 2026) | Prochaine : Étape 2 (Jr Penetration Tester)**

| Module / Room | Statut | Date | Notes |
|---|---|---|---|
| Intro (offensive / defensive security) | fait | fin juin 2026 | Offensive + Defensive Security Intro (théorie + pratique) |
| Search Skills | fait | fin juin 2026 | Recherche efficace d'informations |
| Linux Fundamentals Part 1-2-3 | fait | 2026-07-01 | Navigation, find/grep, opérateurs, processus, services |
| Windows Fundamentals Part 1-2-3 | fait | 2026-07-09 | GUI, NTFS, System32, comptes, UAC, outils système, cmd |
| Active Directory Basics | fait | 2026-07-09 | Domaine, DC, OU, groupes, GPO, comptes de domaine, délégation, RDP |
| Command Line (module 4 : Windows CMD, PowerShell, shells Linux) | fait | 2026-07-23 | cmd approfondi, PowerShell (cmdlets, objets, pipe), shells Linux |
| Networking (module 5) | fait | 2026-08-01 | Concepts, Essentials, Core Protocols, Secure Protocols, Wireshark, **Tcpdump** (capture et filtres en CLI), **Nmap** (host discovery, scans TCP/UDP, OS/versions, timing, formats de sortie) |
| Cloud Security Fundamentals | fait | 2026-07-23 | Modèles de service (IaaS/PaaS/SaaS), IAM, stockage/exposition, réseau cloud, compute, responsabilité partagée |
| Cryptography (module 6) | fait | 2026-08-06 | Cryptography Basics + Public Key Crypto Basics (RSA, DH, clés SSH, signatures/certificats, PGP/GPG) + Hashing Basics (collisions, salt, encodage) + **John the Ripper** (dictionnaire, formats, unshadow, X2john, NTLM/shadow) |
| Exploitation Basics (module 7) | fait | 2026-08-12 | Moniker Link (CVE-2024-21413), Metasploit (framework, modules, sessions), **Meterpreter** (sysinfo, ps, migrate, hashdump, shell, search/loot), salle **Blue / EternalBlue MS17-010** (scan nmap + script vuln, exploitation, migration, hashdump, crackage NTLM, flags). Playbook Blue complet dans GRIMOIRE.md |
| Web (module 8) | fait | 2026-08-28 | Web App Basics + JS Essentials, SQL Fundamentals + SQLi + SQLMap, Web Services/API, Burp Suite, Hydra, Shells (reverse/bind + stabilisation TTY). Grimoire enrichi, section complète orientée entretien |
| Défense (module 10 : SOC, Forensics, IR, Logs) | fait | 2026-09 | Intro Defensive Security (FakeBank, SOC/DFIR/Threat Intel), SOC Fundamentals (People/Process/Tech, 5 W, L1/L2/L3), Digital Forensics (NIST, chaîne de possession, ordre de volatilité, write blockers, pdfinfo/exiftool), Incident Response (PICERL, playbook/runbook, AV/EDR), Logs (Event IDs Windows, Apache, cat/grep/less). Grimoire enrichi (fiche complète module 10, entretien-ready) |
| Solutions de sécurité (module 11 : SIEM, firewall, IDS, scan de vulns) | fait | 2026-09-21 | Intro to SIEM (host/network-centric, corrélation, règles), Firewall Fundamentals (stateless/stateful/proxy/NGFW, ufw), IDS & Snort (HIDS/NIDS, signature/anomaly, modes, règles), Vulnerability Scanning (Nessus/OpenVAS, CVE/CVSS). Snort Challenge complété de bout en bout (règles TCP/FTP/PNG/GIF, content:, lecture des paquets). Fiche Snort en pratique dans GRIMOIRE.md |
| **Python : bases** | **fait** | 2026-08-02 | Room **Python Basics** terminée : variables, types, opérateurs, if/elif/else, boucles while et for, fonctions, fichiers, imports. Projets `shipping.py` et `bitcoin.py` écrits. Fiche complète dans **GRIMOIRE-PYTHON.md**. Reste à travailler : `argparse` et l'écriture de scripts autonomes |
| **Jalon SEC1 (Cyber Security 101 complet)** | ✅ fait | 2026-09-21 | Parcours Cyber Security 101 terminé intégralement. Fin de l'Étape 1 (Fondations) |

> Statuts : "a faire" / "en cours" / "fait". Aligner la liste sur ce que MON interface TryHackMe affiche.

---

## Les 5 étapes en un coup d'oeil

| Étape | Quand | Contenu | Coût |
|---|---|---|---|
| **1. Fondations** | juil. à sept. 2026 | Cyber Security 101, SEC1, démarrage Python | Abo THM |
| **2. Offensif débutant** | oct. à déc. 2026 | Jr Penetration Tester, Python, prise de notes | Abo THM |
| **3. Web, API, visibilité** | janv. à juin 2027 | PortSwigger, Burp, OWASP Top 10, écrits publics, bug bounty | Abo THM |
| **4. Spécialisation IA + CPTS** | juil. à déc. 2027 | OWASP LLM Top 10, MITRE ATLAS, injection de prompt, cloud, HTB Academy | ~295 000 FCFA |
| **5. Certification et marché** | janv. à juin 2028 | Examen CPTS, candidatures, premières missions | 0 |

Détail complet dans ROADMAP.md.

---

## Points de contrôle (à relire à chaque date, sans tricher)

> Écrits à froid le 26 juillet 2026. Ils existent pour que la décision d'ajuster se prenne sur des faits, pas dans un moment de découragement.

### Contrôle 1 : décembre 2026 (mois 6) - statut : à venir
- [ ] Cyber Security 101 terminé, SEC1 obtenu
- [ ] Je sais écrire un script Python de 30 lignes sans aide
- [ ] Rythme moyen tenu au-dessus de 9h/semaine sur 6 mois

**Si non atteint :** problème de rythme ou de méthode, pas de marché. Corriger le rythme, ne pas changer de cap.

### Contrôle 2 : juin 2027 (mois 12) - statut : à venir
- [ ] Au moins 10 écrits publics en anglais
- [ ] Au moins 1 rapport bug bounty soumis (accepté ou refusé, peu importe)
- [ ] Au moins 1 conversation réelle avec quelqu'un du métier
- [ ] Web et API maîtrisés au niveau PortSwigger

**Si non atteint :** problème de visibilité, pas de compétence. Arrêter d'apprendre 2 mois, ne faire que produire.

### Contrôle 3 : décembre 2027 (mois 18) - LE DÉCISIF - statut : à venir
- [ ] Au moins une réponse positive à une candidature, ou une mission payée même à 50 000 FCFA
- [ ] Compétence IA démontrable publiquement
- [ ] **Décision prise :** sécurité IA remote, fintech local, ou combinaison

**Critère d'arrêt écrit à l'avance :** si après 20 candidatures sérieuses, aucune réponse, aucun entretien, aucune mission, alors réorientation vers sécurité défensive, cloud ou administration système. Le socle acquis se réutilise intégralement. **18 mois engagés, pas 3 ans.**

---

## Suivi hebdomadaire des heures (le coeur de l'engagement)

> Cible : 11-12h/semaine. Noter les heures RÉELLES, même quand c'est peu.
> L'honnêteté ici, c'est ce qui permet d'ajuster avant de dérailler.

| Semaine | Cible | Fait | Ce qui a été fait / blocages |
|---|---|---|---|
| S1 (fin juin - début juil. 2026) | 11h | ~4,5h | Intros + Search Skills + Linux Fundamentals 1-3 |
| S2 (6 au 12 juil. 2026) | 11h | ~12h | Module Windows and AD Fundamentals (Windows Fund 1-2-3 + AD Basics). Module très dur, nombreuses galères RDP. Cible atteinte |
| S3 (13 au 19 juil. 2026) | 11h | ~13h | Module Command Line (cmd, PowerShell, shells Linux) + début Networking |
| S4 (20 au 26 juil. 2026) | 11h | ~13h **(à confirmer)** | Networking : Concepts, Essentials, Core Protocols, Secure Protocols, Wireshark: The Basics. Semaine clôturée le dimanche 26 |

**Total à ce jour : ~41,5h en 4 semaines. Cible atteinte 3 semaines sur 4.**

---

## Semaines de repos (obligatoires, planifiées)

> Une semaine à zéro heure toutes les 8 semaines. Arrêt complet, pas rattrapage.
> Raison : le risque numéro un de ce plan est l'épuisement, pas l'IA ni le choix de spécialité. Ce rythme s'ajoute au travail et au trading.

| Semaine prévue | Prise ? | Note |
|---|---|---|
| mi-septembre 2026 | à venir | |
| mi-novembre 2026 | à venir | |
| mi-janvier 2027 | à venir | |
| mi-mars 2027 | à venir | |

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
- Naviguer dans Wireshark : les 5 zones de l'interface et les 3 panneaux (List, Details, Bytes)
- Lire un paquet couche par couche selon le modèle OSI (frame, MAC, IP, TCP/UDP, protocole applicatif, données)
- Retrouver un paquet dans une grosse capture (Go to, Ctrl+F avec le bon panneau, marquage, commentaires)
- Extraire un fichier transféré sur le réseau (File > Export Objects)
- Vérifier l'intégrité et l'identité d'une capture (Statistics > Capture File Properties : hash, commentaires, nombre de paquets)
- Filtrer sans écrire de requête (Apply as Filter, Prepare as Filter, Conversation Filter, Apply as Column, Follow Stream)
- Distinguer capture filter (ce qui est enregistré, irréversible) et display filter (ce qui est affiché, réversible)
- Lire l'Expert Info et ses 4 sévérités (Chat, Note, Warn, Error) en sachant que ce sont des suggestions, pas des verdicts
- Mener une chaîne d'exploitation complète avec Metasploit : scan, recherche de module, réglage (RHOSTS/LHOST), exploit
- Identifier la vulnérabilité d'une cible avec `nmap --script vuln` et compter les ports ouverts sous un seuil
- Utiliser Meterpreter en post-exploitation : sysinfo, ps, migrate, hashdump, shell, search/download
- Comprendre et exécuter l'attaque EternalBlue (MS17-010) sur SMBv1, de bout en bout
- Extraire les hash NTLM (hashdump), isoler le NTHash et le casser hors ligne avec John (`--format=NT`)
- Savoir où Windows range les mots de passe (base SAM, lsass.exe) et où un attaquant fouille (Documents, Desktop, Downloads)
- Distinguer les commandes selon le contexte : `cat` en Meterpreter, `type` en cmd.exe
- Écrire un programme Python simple : variables, types, opérateurs, conditions, boucles
- Écrire une fonction avec paramètres et valeur de retour (`def`, `return`), et distinguer `return` de `print`
- Lire et écrire un fichier en Python (`open`, `read`, `readlines`, `write`, `with`)
- Importer une bibliothèque et installer un paquet externe avec `pip`
- Lire un message d'erreur Python et savoir où chercher selon son type (SyntaxError, NameError, TypeError...)
- Calculer un modulo à la main et expliquer pourquoi il n'est pas réversible
- Poser une opération XOR bit à bit et s'en servir pour chiffrer puis déchiffrer avec la même clé
- Expliquer pourquoi XOR seul est faible (réutilisation de clé, clair connu) et ce qu'est un one-time pad
- Chiffrer et déchiffrer un message avec César, et expliquer le rôle du `% 26` dans le retour au début de l'alphabet
- Casser un César sans la clé : brute-force des 25 décalages ou analyse de fréquence
- Trier une alerte SOC avec la matrice des 5 W (What/When/Where/Who/Why) et distinguer vrai/faux positif
- Situer les analystes SOC par niveau (L1 tri, L2 investigation, L3 threat hunting)
- Connaître les Event IDs Windows clés (4624/4625 connexion OK/échec, 4720 création de compte, 104 logs effacés, 4688 processus)
- Analyser un access log Apache et un log Linux en CLI (cat, grep par IP, less avec `/` et `n`)
- Expliquer la méthodo forensics NIST, la chaîne de possession, l'ordre de volatilité (RAM avant disque) et le rôle des write blockers
- Extraire des métadonnées de fichiers (pdfinfo pour les PDF, exiftool pour les images/GPS)
- Dérouler un cycle de réponse à incident SANS PICERL et distinguer playbook (stratégie) / runbook (technique)
- Distinguer AV et EDR, et le rôle d'un SIEM (collecte, normalisation, corrélation, alerte)
- Distinguer logs host-centric et network-centric, et lire une règle de détection SIEM
- Classer les pare-feu par type et couche OSI (stateless/stateful L3-L4, proxy L7, NGFW L3-L7) et écrire des règles ufw
- Distinguer IDS/IPS, HIDS/NIDS, détection par signature vs anomalie, et connaître les 3 modes de Snort
- Écrire une règle Snort de base (action, protocole, sid, rev) et l'exécuter sur un pcap
- Distinguer scan authentifié/non authentifié et interne/externe, et expliquer CVE (MITRE) vs CVSS (score 0-10)

---

## Journal / décisions

| Date | Note |
|---|---|
| 2026-09-21 | **🎉 Cyber Security 101 TERMINÉ → jalon SEC1 obtenu, Étape 1 (Fondations) bouclée.** Module 11 (Solutions de sécurité) achevé, dont le **Snort Challenge** complété de bout en bout (règles TCP port 80/21, FTP avec `content:` sur les codes 530/230/331, détection PNG/GIF par signature, lecture des paquets via `snort -r -n -v`, extraction du nom de logiciel "Adobe ImageReady" et du format "GIF89a"). Nombreuses galères Snort résolues et capitalisées dans une fiche "Snort en pratique" (Snort 2 vs 3, `->` vs `<>`, `0 rules read`, `-q` masque le compte, vider le log). **Intégration d'une bibliothèque de référence majeure : `grimoire-cyber/`** (31 thèmes FR **et** EN + 3 annexes, ~114k mots), issue des fichiers perso d'Abdoulaye (zip Markdown structuré), poussée dans le repo ; complémentaire du GRIMOIRE.md perso. Vérifié que le PDF "Malware et Principes" est déjà entièrement couvert par les thèmes 28-31 (rien à dupliquer). **Prochaine étape : Étape 2, parcours Jr Penetration Tester.** |
| 2026-09-09 | **Grimoire rendu déployable pour les modules 10 (Défense) et 11 (Solutions de sécurité).** Constat de départ : le grimoire couvrait les modules mais pas assez en profondeur, il ne répondait pas à une série de questions THM sur des modules déjà vus. Correction à partir des deux fichiers de notes (`tryhackme cours.txt` = dump du cours avec les réponses, `p.txt` = synthèse Gemini avec les pièges rencontrés) : ajout de deux grandes fiches complètes et orientées entretien. **Module 10** : Intro Defensive Security, SOC Fundamentals (People/Process/Tech, 5 W, L1/L2/L3), Digital Forensics (NIST, chaîne de possession, ordre de volatilité, write blockers, pdfinfo/exiftool + piège coordonnées GPS), Incident Response (PICERL, playbook/runbook, AV/EDR), Logs (tableau des Event IDs Windows, access log Apache, cat/grep/less + piège téléchargement `.log`). **Module 11** : Intro to SIEM (host/network-centric, corrélation, règles, Event ID 104/4688), Firewall (4 types + couches OSI, ufw, piège ports Windows sans espace), IDS & Snort (HIDS/NIDS, signature/anomaly, 3 modes, format de règle, commandes), Vulnerability Scanning (authentifié/non, Nessus/Qualys/Nexpose/OpenVAS, CVE/CVSS, OpenVAS via Docker). Index cliquable et index anti-blocage enrichis (9 nouvelles situations), ~35 entrées de glossaire ajoutées, 14 compétences ajoutées. Chaque piège de `p.txt` est documenté pour que le grimoire réponde vraiment aux questions en Ctrl+F. |
| 2026-08-12 | **Module 7 Exploitation Basics terminé.** Grimoire enrichi à partir des notes de session (dont un doc de synthèse Gemini, relu et corrigé, pas recopié) : fiche **Meterpreter** (reconnaissance, fichiers, élévation, session), fiche **migrate** (règle de choix du processus, pas le PID), et un **playbook complet de la salle Blue** en 7 étapes (scan nmap + comptage de ports + script vuln, exploitation EternalBlue, migration, hashdump, crackage, emplacements des flags). 10 entrées de glossaire (Meterpreter, EternalBlue, SMB, base SAM, lsass, hashdump, migrate, NTHash, loot). Corrections apportées au doc Gemini : le PID de migration n'est pas une donnée à mémoriser (il change à chaque boot), et les valeurs de mots de passe/flags ne sont pas stockées (méthode oui, réponses non). |
| 2026-08-01 | **Grimoire, passe complète sur les exemples de commandes.** Revue du fichier du début à la fin : les concepts étaient bons mais Nmap, Tcpdump, cmd et PowerShell n'avaient aucun exemple copiable, seulement des tableaux "option → ce qu'elle fait". Ajouts : une section **"Comment se construit une commande"** en tête de la section 3 (les 4 règles de placement, dont "la cible va toujours à la fin" et "l'ordre des options n'a aucune importance"), une **anatomie visuelle** pour nmap et tcpdump, une **colonne Exemple complet** sur tous les tableaux de commandes, et deux blocs **"Recettes prêtes à copier"** (8 commandes nmap, 9 commandes tcpdump) dans l'ordre réel d'utilisation. Grimoire passé de 1147 à 1433 lignes. |
| 2026-08-01 | **Grimoire, section Cryptographie complétée.** Relecture de la fiche écrite dans la journée : vocabulaire et familles de chiffrement corrects, mais modulo réduit à un seul exemple, XOR sans aucun exemple concret, et chiffrement de César totalement absent. Ajout de trois sous-fiches détaillées (modulo avec méthode de calcul et tableau d'exemples, XOR avec table de vérité et chiffrement complet d'une lettre en binaire, César avec formules, exemple HELLO vers KHOOR et méthodes de cassage). 9 entrées de glossaire ajoutées (modulo, XOR, César, ROT13, one-time pad, analyse de fréquence, known plaintext, CyberChef). |
| 2026-07-26 | **Room Wireshark: The Basics terminée.** Grimoire enrichi : section Wireshark passée de "filtres et déchiffrement TLS" à une référence complète (interface, dissection OSI en 7 couches, navigation et recherche, marquage et commentaires, export de paquets et d'objets, Expert Info, les 6 méthodes de filtrage au clic droit, capture filter vs display filter, pièges). Wireshark et nmap ajoutés au tableau des outils. |
| 2026-07-26 | **Révision majeure du cap.** Objectif final clarifié : sécurité des applications d'IA (et non pentest générique). OSCP reporté au profit du CPTS : ~295 000 FCFA au lieu de ~1 050 000, pour un niveau technique comparable et un objectif mieux servi. Plan étendu de 12 à 24 mois, en 5 étapes. Ajout de Python (1h/sem dès maintenant), de la production publique dès le mois 9, de 3 points de contrôle avec critère d'arrêt écrit, et de semaines de repos planifiées. Prix des certifications vérifiés le jour même. Voir ROADMAP.md, section "Historique des décisions". |
| 2026-07-26 | Troisième machine équipée : dépôt cloné hors OneDrive dans `C:\Users\pc\Cyber\oscp-prep` (OneDrive corrompt les dépôts Git). Identité Git uniformisée sur `Abdoulaye Coulibaly <ac6740@gmail.com>`. **Attention : l'horloge de Git sur cette machine retarde d'environ 2 jours sur celle de Windows. Les dates de commit peuvent être fausses, les dates écrites dans ce fichier sont les bonnes.** |
| 2026-07-24 | Session Jarvis (Yanfil) sur le PC du boulot : module Networking, Secure Protocols terminé (déchiffrement TLS réussi dans Wireshark), Wireshark: The Basics entamé. Resynchronisation des deux machines (merge puis fast-forward). |
| 2026-07-23 | Modules Command Line (4) et Cloud Security Fundamentals terminés, Networking (5) bien avancé (Secure Protocols en cours), ~20-30h. Grimoire enrichi (sections Command Line, Networking, Cloud). |
| 2026-07-09 | Module Windows and AD Fundamentals terminé (Windows Fund 1-2-3 + AD Basics), ~10-15h. Module très dur, galères RDP surmontées. Grimoire enrichi (sections Windows + Active Directory). |
| 2026-07-01 | Linux Fundamentals 1-3 terminés. Grimoire enrichi (Linux + angle cyber + méthodes de flags). |
| fin juin 2026 | Système de sync GitHub privé en place (oscp-prep), travail sur 2 machines. |
| fin juin 2026 | Engagement pris : OSCP en 12 mois, rythme cible 11-12h/sem. Roadmap en 4 phases. (Révisé le 2026-07-24.) |
