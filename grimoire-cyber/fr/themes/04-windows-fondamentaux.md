---
titre: "Windows — Fondamentaux, sécurité et Active Directory"
theme: "Systèmes / Windows"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Windows Fundamentals 1"
  - "Windows Fundamentals 2"
  - "Windows Fundamentals 3"
tags: [windows, ntfs, registre, uac, sid, defender, bitlocker, active-directory, kerberos]
maj: 2026-09-20
---

# Windows — Fondamentaux, sécurité et Active Directory

> **En une phrase.** Linux domine les serveurs, mais **Windows règne sur les postes de
> travail et les réseaux d'entreprise**. Or c'est là que vivent les humains, leurs mots de
> passe et leurs droits d'administration — et c'est presque toujours par un poste Windows,
> puis par **Active Directory**, qu'on prend le contrôle d'une organisation entière.

**Analogie directrice.** Si une machine Linux est un navire (chapitre 01), un réseau
Windows d'entreprise est une **ville fortifiée**. Chaque poste est une maison ; le
**contrôleur de domaine** (Active Directory) est l'hôtel de ville qui délivre les papiers
d'identité de tous les habitants. Prendre une maison est utile ; prendre l'hôtel de ville,
c'est prendre la ville. Tout l'art offensif sur Windows tend vers l'hôtel de ville.

---

## 1. Éditions et architecture

Windows existe en éditions **Home**, **Pro**, **Enterprise**, **Education**, et en versions
**serveur** (Windows Server). En entreprise, c'est **Pro/Enterprise** — les seules à pouvoir
rejoindre un **domaine** Active Directory, ce qui les rend intéressantes pour l'attaquant.

Deux notions structurantes :

- **Le noyau NT** : le cœur du système, comme le noyau Linux mais propriétaire.
- **Le compte SYSTEM** : l'équivalent Windows de root — plus puissant encore que
  l'Administrateur. Beaucoup de services tournent en `NT AUTHORITY\SYSTEM`. **Obtenir
  SYSTEM est l'objectif ultime sur une machine Windows.**

| Windows | Linux (équivalent conceptuel) |
|---|---|
| `NT AUTHORITY\SYSTEM` | root (UID 0) — et au-delà |
| `Administrator` | un utilisateur du groupe `sudo` |
| Registre | `/etc` (la configuration centralisée) |
| Services | daemons / systemd |
| `C:\Windows\System32` | `/usr/bin` + `/etc` mélangés |
| Active Directory | LDAP + Kerberos + gestion centralisée |

---

## 2. Le système de fichiers : NTFS et System32

Windows utilise **NTFS** (*New Technology File System*). À la différence de Linux, il part de
**lettres de lecteur** (`C:`, `D:`) et non d'une racine unique. Le séparateur est
l'**antislash** `\` (et non `/`).

Dossiers à connaître :

| Chemin | Rôle | Intérêt pour l'agent |
|---|---|---|
| `C:\Windows\System32` | Le cœur du système : binaires, DLL, config | Là où vivent `cmd`, `powershell`, les outils LOLBAS |
| `C:\Windows\System32\config\SAM` | Base des comptes locaux (hachages) | La cible — équivalent de `/etc/shadow` |
| `C:\Users\<nom>` | Profils utilisateurs | Documents, `AppData`, secrets |
| `C:\Users\<nom>\AppData` | Données d'applications (caché) | Jetons, historiques, identifiants stockés |
| `C:\Windows\Temp`, `%TEMP%` | Fichiers temporaires | Zone de dépôt de l'attaquant |
| `C:\ProgramData` | Données partagées entre utilisateurs | Souvent mal protégé |

> **Le piège de System32.** Contre-intuitivement, **`System32` contient les binaires
> 64 bits**, tandis que `SysWOW64` contient les 32 bits. Nommage historique piégeux — à ne
> jamais confondre.

> **Penser comme un agent — les flux de données alternatifs (ADS).** NTFS permet de cacher
> des données dans des **flux alternatifs** attachés à un fichier, invisibles dans
> l'explorateur et même à un `dir` normal :
>
> ```cmd
> echo charge_malveillante > fichier.txt:cache.exe   :: cacher
> dir /R                                              :: RÉVÉLER les ADS
> ```
>
> C'est une technique classique de **dissimulation de malware** — et une belle illustration
> du principe « désobéir » : ce que l'explorateur ne montre pas existe quand même.

---

## 3. Comptes, SID et le fichier SAM

Chaque compte Windows est identifié non par un nom, mais par un **SID** (*Security
Identifier*), une longue chaîne unique :

```
S-1-5-21-1004336348-1177238915-682003330-1013
                                            └─┬─┘
                                              └── RID (Relative ID)
```

Le **RID** en fin de SID est parlant : **`500` = le compte Administrateur intégré**,
`501` = Invité, et les comptes utilisateurs commencent à `1000`. Repérer un RID 500, c'est
repérer l'administrateur — quel que soit le nom qu'on lui a donné.

**Les hachages sont dans la base SAM** (`C:\Windows\System32\config\SAM`), verrouillée tant
que le système tourne. On l'extrait via des techniques dédiées (mimikatz, `reg save`, copie
via Volume Shadow Copy). Ces hachages **NTLM** peuvent être cassés (voir
[[15-crypto-cassage-mots-de-passe]]) — ou **rejoués tels quels** sans être cassés
(*Pass-the-Hash*).

> **Penser comme un agent — Pass-the-Hash.** Sous Windows, pour beaucoup de protocoles,
> **le hachage NTLM *est* le mot de passe** : on n'a pas besoin de le déchiffrer, on
> l'envoie directement pour s'authentifier. Voler un hachage suffit à se faire passer pour
> l'utilisateur. C'est une faille de conception historique du protocole — un cas d'école du
> chapitre [[14-crypto-hachage]].

---

## 4. UAC — le contrôle de compte utilisateur

L'**UAC** (*User Account Control*) est la fenêtre « Voulez-vous autoriser cette application
à apporter des modifications ? ». Même un administrateur travaille par défaut avec un
**jeton restreint** ; l'UAC est la marche à franchir pour utiliser ses pleins droits.

> **Penser comme un agent — le contournement d'UAC.** L'UAC n'est **pas** une frontière de
> sécurité au sens strict (Microsoft le dit lui-même). De nombreux **binaires système
> auto-élévateurs** (`fodhelper.exe`, `eventvwr.exe`) permettent de passer d'administrateur
> restreint à administrateur complet **sans déclencher la fenêtre** — c'est le *UAC
> bypass*. Le message « voulez-vous autoriser ? » suppose que l'utilisateur passera
> toujours par la porte ; l'agent entre par la fenêtre auto-élévatrice.

---

## 5. Le registre Windows

Le **registre** est la base de données hiérarchique centrale de toute la configuration
Windows — l'équivalent de `/etc` sous Linux, mais unifié. On l'explore avec `regedit` ou en
ligne de commande avec `reg`.

Les cinq ruches (*hives*) racines :

| Ruche | Contenu |
|---|---|
| `HKEY_LOCAL_MACHINE` (HKLM) | Configuration de la **machine** (tous utilisateurs) |
| `HKEY_CURRENT_USER` (HKCU) | Configuration de l'**utilisateur** courant |
| `HKEY_CLASSES_ROOT` | Associations de fichiers |
| `HKEY_USERS` | Profils de tous les utilisateurs |
| `HKEY_CURRENT_CONFIG` | Profil matériel courant |

> **Penser comme un agent — le registre comme lieu de persistance.** Les clés `Run` sont le
> premier réflexe d'un attaquant qui veut survivre à un redémarrage :
>
> ```cmd
> reg query HKLM\Software\Microsoft\Windows\CurrentVersion\Run
> reg query HKCU\Software\Microsoft\Windows\CurrentVersion\Run
> ```
>
> Tout programme listé ici démarre **automatiquement** à l'ouverture de session. Y ajouter
> sa charge = persistance. C'est aussi la première clé qu'un analyste inspecte. Le registre
> stocke également des **identifiants** (sessions enregistrées, VNC, PuTTY) et les clés
> `AlwaysInstallElevated` — un vecteur d'escalade direct.

---

## 6. La sécurité Windows intégrée

Windows embarque toute une pile défensive qu'il faut connaître — pour l'utiliser côté
défense, et pour la contourner côté offensive.

| Mécanisme | Rôle | Lecture offensive |
|---|---|---|
| **Microsoft Defender** | Antivirus/EDR intégré | À évader (obfuscation, chargement en mémoire, AMSI bypass) |
| **Pare-feu Windows** | Filtrage réseau entrant/sortant | Peut bloquer un reverse shell — choisir un port autorisé (443) |
| **SmartScreen** | Réputation des fichiers/URL | Bloque les exécutables inconnus téléchargés |
| **BitLocker** | Chiffrement complet du disque | Protège les données au repos (vol physique) |
| **Volume Shadow Copy (VSS)** | Instantanés du disque | **Détourné** pour copier des fichiers verrouillés (SAM, NTDS.dit) |
| **UAC** | Élévation contrôlée | Contournable (§4) |

> **Penser comme un agent — VSS retourné contre le système.** Le *Volume Shadow Copy
> Service* sert à faire des sauvegardes en créant des instantanés cohérents. Mais un
> instantané contient une copie de fichiers normalement **verrouillés** — dont la base SAM
> et, sur un contrôleur de domaine, le **`NTDS.dit`** qui contient *tous* les hachages du
> domaine. `vssadmin` ou `ntdsutil` permettent d'en extraire ces trésors. Un outil de
> sauvegarde devient un outil d'exfiltration de hachages.

> **AMSI et l'évasion de Defender.** L'**AMSI** (*Antimalware Scan Interface*) permet à
> Defender d'inspecter les scripts PowerShell **au moment de l'exécution**, même
> obfusqués. Le contourner (patch mémoire de l'AMSI) est une étape quasi obligée de tout
> usage offensif de PowerShell — voir [[05-windows-powershell]].

---

## 7. Active Directory — le cœur du réseau d'entreprise

C'est **le** sujet Windows qui compte en sécurité offensive. **Active Directory (AD)** est
l'annuaire centralisé qui gère, pour toute une organisation, les **utilisateurs**, les
**machines**, les **groupes** et les **politiques**. Le serveur qui l'héberge est le
**contrôleur de domaine** (*Domain Controller*, DC).

**Analogie.** AD est l'état civil d'un pays. Chaque citoyen (utilisateur) et chaque véhicule
(machine) y est enregistré. Le contrôleur de domaine délivre les cartes d'identité et
vérifie qui a le droit d'entrer où. **Qui contrôle l'état civil contrôle le pays** — d'où
l'obsession de l'attaquant pour le DC.

### 7.1 Le vocabulaire indispensable

| Terme | Définition |
|---|---|
| **Domaine** | Un ensemble d'objets (utilisateurs, machines) sous une administration commune |
| **Contrôleur de domaine (DC)** | Le serveur qui héberge AD et authentifie tout le monde |
| **OU** (*Organizational Unit*) | Un dossier logique pour ranger et déléguer (ex. « Comptabilité ») |
| **GPO** (*Group Policy Object*) | Une politique appliquée à des OU : mots de passe, restrictions, scripts |
| **Arbre / Forêt** | Regroupements de domaines ; la **forêt** est la frontière de sécurité ultime |
| **Approbation (*trust*)** | Relation permettant à un domaine de faire confiance à un autre |
| **NTDS.dit** | La base de données d'AD sur le DC — contient **tous les hachages du domaine** |

### 7.2 L'authentification : NTLM et Kerberos

Deux protocoles coexistent :

- **NTLM** : ancien, par défi-réponse. Vulnérable au *Pass-the-Hash* et au *relais NTLM*.
- **Kerberos** : moderne, à base de **tickets**. L'utilisateur obtient un *ticket* (TGT) du
  DC, qu'il présente pour accéder aux services. Plus sûr, mais cible d'attaques
  spécifiques.

> **Penser comme un agent — la famille Kerberos.** Les attaques Kerberos sont le pain
> quotidien d'un pentest AD :
> - **Kerberoasting** : demander des tickets de service pour des comptes de service, puis
>   casser leur hachage hors-ligne (souvent des mots de passe faibles).
> - **AS-REP Roasting** : cibler les comptes sans pré-authentification Kerberos.
> - **Pass-the-Ticket** : rejouer un ticket volé.
> - **Golden Ticket** : avec le hachage du compte `krbtgt` (obtenu en compromettant le DC),
>   forger des tickets **valides pour n'importe qui, indéfiniment**. C'est la clé maîtresse
>   de tout le royaume.

### 7.3 Le chemin type d'une attaque AD

```
1. ACCÈS INITIAL     Phishing / service vulnérable → un compte utilisateur simple
2. RECONNAISSANCE    BloodHound cartographie le domaine : qui est admin de quoi
3. MOUVEMENT LATÉRAL Pass-the-Hash, réutilisation de mots de passe → d'autres machines
4. ESCALADE          Kerberoasting, GPO abusive, ACL mal réglées → compte privilégié
5. DOMINATION        Compromission du DC → NTDS.dit → tous les hachages → Golden Ticket
6. PERSISTANCE       Golden Ticket, compte caché : on garde le domaine « pour toujours »
```

> **BloodHound**, l'outil qui a changé le jeu : il modélise AD comme un **graphe** et calcule
> automatiquement *le chemin le plus court* entre un compte lambda et « Administrateur du
> domaine ». Il matérialise le principe du maillon faible : dans un AD réel, il existe
> presque toujours une chaîne de droits mal réglés qui mène au sommet.

---

## 8. Penser comme un agent — la synthèse Windows

| Objectif | Sur la machine | Dans le domaine |
|---|---|---|
| Qui suis-je ? | `whoami /priv`, `whoami /groups` | `whoami /fqdn` |
| Voler des identifiants | SAM, mimikatz, LSASS en mémoire | Kerberoasting, NTDS.dit |
| Escalader | UAC bypass, service faible, `AlwaysInstallElevated` | ACL/GPO abusives, délégation |
| Se déplacer | — | Pass-the-Hash, Pass-the-Ticket, PsExec |
| Dominer | SYSTEM | Compromission du DC → krbtgt |
| Persister | clé `Run`, tâche planifiée, service | Golden Ticket, compte fantôme |

Le fil rouge : sur Windows, **on vole rarement un mot de passe en clair**. On vole des
**hachages** et des **tickets**, et on les **rejoue**. La force du mot de passe protège mal
un système où le hachage suffit à s'authentifier.

---

## 9. Désobéir

- **On te dit « ce fichier n'existe pas » (explorateur).** Un flux ADS, un fichier caché,
  un attribut système : l'explorateur *choisit* de ne pas l'afficher. `dir /A /R` ne
  choisit pas — il montre tout.
- **On te dit « vous n'êtes pas administrateur ».** Tu l'es peut-être à moitié (jeton
  restreint UAC), et un binaire auto-élévateur te rend l'autre moitié sans rien demander.
- **On te dit « le mot de passe est solide ».** Sur Windows, on ne casse pas toujours le mot
  de passe : le **hachage** rejoué (Pass-the-Hash) ou le **ticket** volé (Pass-the-Ticket)
  ouvrent la porte sans jamais connaître le secret. On attaque la *représentation* du mot
  de passe, pas le mot de passe.
- **On te dit « Defender protège la machine ».** Defender inspecte ce qui passe par les
  canaux qu'il surveille. Charger le code **en mémoire**, patcher l'AMSI, vivre sur les
  binaires légitimes du système (*LOLBAS*) : on opère dans ses angles morts.
- **On te dit « ce compte de service est anodin ».** Un compte de service Kerberoastable
  avec un mot de passe faible est une brèche béante vers le domaine. L'anodin est souvent
  le maillon faible.

> **Principe.** Windows en entreprise est un château de cartes de **confiances** : la
> machine fait confiance au domaine, le domaine fait confiance à ses contrôleurs, les
> protocoles font confiance aux hachages et aux tickets. L'agent ne casse pas les murs — il
> exploite les **relations de confiance** mal calibrées. C'est pour ça que BloodHound
> cartographie des *chemins*, pas des murs.

---

## À retenir

1. **SYSTEM > Administrator** : SYSTEM est le vrai « root » de Windows.
2. **RID 500** = le compte Administrateur intégré, quel que soit son nom.
3. **La base SAM** (comptes locaux) et **NTDS.dit** (domaine) contiennent les hachages —
   les cibles suprêmes.
4. **Le hachage suffit** : Pass-the-Hash / Pass-the-Ticket contournent le cassage.
5. **Le registre** (clés `Run`) et les **tâches planifiées** sont les lieux de persistance.
6. **Active Directory** est l'objectif final : compromettre le **contrôleur de domaine**,
   c'est posséder toute l'organisation.
7. **BloodHound** trouve automatiquement le chemin du maillon faible jusqu'à « Domain
   Admin ».

---

## Voir aussi

- [[05-windows-powershell]] — la ligne de commande et PowerShell offensif
- [[14-crypto-hachage]] — NTLM, Pass-the-Hash en profondeur
- [[15-crypto-cassage-mots-de-passe]] — casser les hachages SAM/NTDS
- [[01-linux-ligne-de-commande]] — le pendant Linux (comparaison des modèles)
- Fiches salles : [[../salles/windows-fundamentals-1]], [[../salles/windows-fundamentals-2]], [[../salles/windows-fundamentals-3]]
