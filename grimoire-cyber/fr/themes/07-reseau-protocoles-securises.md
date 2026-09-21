---
titre: "Réseau — Protocoles sécurisés (TLS, SSH, VPN)"
theme: "Réseau"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Networking Secure Protocols"
tags: [reseau, tls, https, ssh, sftp, vpn, chiffrement, certificats, mitm]
maj: 2026-09-20
---

# Réseau — Protocoles sécurisés (TLS, SSH, VPN)

> **En une phrase.** Les protocoles fondateurs parlent en clair (chapitre 06). La sécurité a
> été **ajoutée par-dessus** : un même protocole, plus une couche de chiffrement, donne sa
> version sécurisée. Comprendre *ce que* cette couche protège — et *ce qu'elle ne protège
> pas* — sépare l'agent qui sait où frapper de celui qui se casse les dents sur du chiffré.

**Analogie directrice.** Un protocole en clair est une carte postale : le facteur, le
voisin, quiconque la manipule peut la lire. Le chiffrement est l'**enveloppe scellée** : le
contenu devient illisible en transit. Mais l'enveloppe ne cache ni l'**adresse** (on voit à
qui tu écris), ni le **fait** que tu écris, ni ce qui se passe **avant** de la sceller et
**après** l'avoir ouverte. L'agent attaque les bords de l'enveloppe.

---

## 1. Le principe : le « S » de sécurité

La plupart des protocoles sécurisés sont simplement leur version en clair **enveloppée dans
TLS** (voir §2) :

| En clair | Port | Sécurisé | Port | Ce qui change |
|---|---|---|---|---|
| HTTP | 80 | **HTTPS** | 443 | Le web chiffré |
| FTP | 21 | **FTPS** | 990 | Transfert de fichiers chiffré |
| SMTP | 25 | **SMTPS** | 465 | Envoi de mail chiffré |
| POP3 | 110 | **POP3S** | 995 | Réception de mail chiffrée |
| IMAP | 143 | **IMAPS** | 993 | Synchro de mail chiffrée |
| Telnet | 23 | **SSH** | 22 | Shell distant chiffré (refonte, pas juste TLS) |

> **La règle mnémotechnique.** Beaucoup de ports sécurisés sont « le port en clair + un
> décalage » ou une valeur voisine à retenir (443, 993, 995, 465, 990). Un scan qui montre
> 993/995 au lieu de 110/143 dit : « cet administrateur a chiffré sa messagerie ». Un scan
> qui montre encore **110/143/21/23 ouverts**, c'est une invitation à sniffer.

---

## 2. TLS — le sceau universel

**TLS** (*Transport Layer Security*, successeur de SSL) est la couche qui chiffre la
majorité du trafic sécurisé d'Internet. Il apporte trois garanties :

1. **Confidentialité** — le contenu est chiffré, illisible en transit.
2. **Intégrité** — toute altération est détectée.
3. **Authentification** — le **certificat** prouve l'identité du serveur.

**La poignée de main TLS** (simplifiée) :

```
Client                                Serveur
  │──────── ClientHello ────────────▶│  "voici les algos que je gère"
  │◀─── ServerHello + Certificat ─────│  "choisissons celui-ci, voici mon identité"
  │   [vérifie le certificat auprès    │
  │    d'une autorité de confiance]    │
  │──── échange de clés (asymétrique)─▶│  on établit une clé de session commune
  │◀════ trafic chiffré (symétrique) ═▶│  la suite est rapide et chiffrée
```

> **Pourquoi asymétrique PUIS symétrique ?** Le chiffrement asymétrique (clé publique) est
> sûr mais lent ; il sert uniquement à **échanger en secret une clé de session**. Ensuite,
> tout le trafic utilise le chiffrement symétrique, rapide. Le meilleur des deux mondes —
> détaillé dans [[12-crypto-bases]] et [[13-crypto-cle-publique]].

**Le certificat** est délivré par une **autorité de certification** (CA) que ton navigateur
juge digne de confiance. C'est ce qui empêche un imposteur de se faire passer pour ta
banque — en théorie.

> **Penser comme un agent — attaquer TLS par les bords.** On ne casse pas AES. On attaque
> autour :
> - **Interception avec certificat forgé.** En Man-in-the-Middle, on présente à la victime
>   *notre* certificat. S'il n'est pas signé par une CA de confiance, le navigateur alerte —
>   mais l'utilisateur **clique souvent sur « continuer quand même »**. La faille n'est pas
>   TLS, c'est l'humain qui ignore l'avertissement.
> - **SSL stripping.** On force la victime à rester en HTTP (clair) au lieu de basculer en
>   HTTPS, en se plaçant entre elle et le serveur. Contré par **HSTS** (voir [[16-web-fondamentaux]]).
> - **Vieilles versions / suites faibles.** SSLv3, TLS 1.0, RC4 : des configurations
>   obsolètes qu'un scan (`sslscan`, `testssl.sh`) révèle et qu'on exploite.
> - **Le métadonnée reste en clair.** Le **SNI** (le nom du site demandé) et le certificat
>   du serveur sont visibles : on sait *à quel* site la victime se connecte, même sans lire
>   le contenu.

---

## 3. SSH — le shell chiffré (le couteau suisse)

**SSH** (*Secure Shell*, port 22) remplace Telnet : un shell distant, mais **chiffré et
authentifié**. C'est le protocole d'administration le plus important sous Linux, et un outil
offensif à part entière.

Vu en détail côté clés dans [[02-linux-utilisateurs-processus]] et
[[13-crypto-cle-publique]]. Ici, ses super-pouvoirs réseau :

```bash
ssh ablo@cible                          # shell distant chiffré
scp fichier ablo@cible:/tmp/            # copie de fichier chiffrée
sftp ablo@cible                         # transfert interactif (remplace FTP)

# --- Le pivoting : la vraie puissance offensive de SSH ---
ssh -L 8080:127.0.0.1:80 ablo@cible     # port forwarding LOCAL :
#   le port 8080 de MA machine → le port 80 interne de la cible
ssh -D 9050 ablo@cible                  # proxy SOCKS dynamique :
#   tout mon trafic sort PAR la cible (pivot vers son réseau interne)
ssh -R 4444:127.0.0.1:22 attaquant@moi  # port forwarding INVERSE :
#   exposer un service interne vers l'extérieur
```

> **Penser comme un agent — SSH comme pivot.** SSH n'est pas qu'un shell : c'est un
> **tunnel**. Une fois un accès obtenu sur une machine à cheval entre deux réseaux, le
> *port forwarding* (`-L`) et le *proxy dynamique* (`-D`) permettent d'atteindre des
> services **internes** normalement inaccessibles (ces fameux services liés à `127.0.0.1` du
> chapitre 02). C'est le mouvement latéral chiffré, à travers un canal parfaitement
> légitime que le pare-feu adore. `-R` (reverse) permet même de ressortir d'un réseau
> cloisonné.

> **SFTP et FTPS, à ne pas confondre.** **SFTP** est un sous-système de **SSH** (rien à voir
> avec FTP, malgré le nom) — simple, sur le port 22. **FTPS** est le vieux **FTP + TLS** —
> plus lourd (ports multiples, mal aimé des pare-feu). En pratique, on préfère SFTP.

---

## 4. VPN — le tunnel privé

Un **VPN** (*Virtual Private Network*) crée un **tunnel chiffré** entre ta machine et un
réseau distant : tu deviens, virtuellement, membre de ce réseau, comme si tu y étais branché
physiquement.

**Analogie.** Le VPN est un tube pneumatique privé creusé à travers l'Internet public :
personne ne voit ce qui y circule, et tu débouches directement à l'intérieur du réseau
distant, derrière son pare-feu.

Deux usages, opposés :

| Usage | Qui | But |
|---|---|---|
| **VPN d'accès distant** | Un employé, un pentesteur | Rejoindre le réseau interne de l'entreprise depuis l'extérieur |
| **VPN de confidentialité** | Un particulier | Masquer son IP et chiffrer son trafic (ex. TryHackMe fournit un VPN pour atteindre les labos) |

> **Penser comme un agent — les deux visages du VPN.**
> - **En reconnaissance/attaque**, le VPN est ta porte d'entrée : beaucoup de labos et de
>   réseaux d'entreprise ne sont atteignables qu'à travers lui. Compromettre un compte VPN
>   d'employé, c'est se retrouver **directement à l'intérieur** du réseau, court-circuitant
>   toutes les défenses périmétriques.
> - **En anonymat**, le VPN déplace la confiance : ton FAI ne voit plus rien, mais le
>   **fournisseur de VPN voit tout**. « Cacher son trafic » avec un VPN, c'est le confier à
>   quelqu'un d'autre. Un agent lucide sait qu'un VPN journalise potentiellement autant
>   qu'un FAI.

---

## 5. Ce que le chiffrement ne protège PAS

Le point le plus important du chapitre. Le chiffrement scelle le **contenu en transit**. Il
laisse à découvert :

| Reste visible / vulnérable | Pourquoi |
|---|---|
| **Les métadonnées** | IP source/destination, taille, horaires, SNI, certificat |
| **Les extrémités** | Avant le chiffrement (ta machine) et après le déchiffrement (le serveur) — c'est là qu'on attaque |
| **L'humain** | Qui clique « continuer » sur un avertissement de certificat |
| **La configuration** | Vieilles versions, suites faibles, certificats expirés/auto-signés |
| **Le déclassement** | Forcer un retour au clair (SSL stripping) si HSTS absent |

> **Le principe fondamental.** « C'est chiffré, donc c'est sûr » est une **erreur de
> débutant**. Le chiffrement protège les données *sur le fil*, entre deux points. L'agent ne
> combat pas le fil — il attaque les **extrémités** (un keylogger sur le poste, un serveur
> compromis), les **métadonnées** (qui parle à qui, quand), la **configuration** (le maillon
> faible cryptographique) et l'**humain** (l'avertissement ignoré). On ne casse pas
> l'enveloppe : on lit par-dessus l'épaule de celui qui l'ouvre.

---

## 6. Désobéir

- **On te dit « ce site est sécurisé, il y a le cadenas ».** Le cadenas prouve seulement que
  la connexion est chiffrée, **pas** que le site est honnête : un site de phishing en HTTPS
  a aussi son cadenas. Le cadenas rassure ; il ne devrait pas.
- **On te dit « le trafic est chiffré, inutile de le capturer ».** Faux : les métadonnées (à
  qui, quand, combien) racontent déjà beaucoup ; et un TLS mal configuré ou un certificat
  accepté à tort ouvre le contenu. On capture toujours — on trie ensuite.
- **On te dit « le VPN te rend anonyme ».** Il déplace la confiance vers le fournisseur, il
  ne la supprime pas. « Anonyme » signifie « visible par quelqu'un d'autre ».
- **On te dit « ce port n'expose qu'un service chiffré, rien à faire ».** Le service reste
  attaquable *au-dessus* du chiffrement (authentification faible, force brute sur SSH/RDP,
  vulnérabilité applicative). Chiffré ne veut pas dire invulnérable.

> **Principe.** Le chiffrement transforme un problème d'écoute en un problème de
> **points d'extrémité, de métadonnées et de configuration**. L'agent compétent ne perd pas
> de temps à attaquer les mathématiques ; il attaque tout ce qui les entoure. Chercher la
> faille là où le chiffrement s'arrête — c'est presque toujours là qu'elle est.

---

## À retenir

1. **Sécurisé = en clair + couche de chiffrement** : HTTPS=HTTP+TLS, POP3S=POP3+TLS…
2. **Ports sécurisés** : 443, 993, 995, 465, 990 ; SSH=22.
3. **TLS** : asymétrique pour échanger la clé, symétrique pour le trafic (rapide).
4. **On n'attaque pas AES** : on attaque les extrémités, les métadonnées, la config,
   l'humain.
5. **SSH est un tunnel** : `-L`, `-D`, `-R` = pivoting et mouvement latéral chiffrés.
6. **Le VPN déplace la confiance** ; compromettre un accès VPN = entrer derrière le
   pare-feu.
7. **Le cadenas ≠ site honnête.** Chiffré ≠ sûr.

---

## Voir aussi

- [[06-reseau-modeles-protocoles]] — les versions en clair et les ports
- [[12-crypto-bases]] — symétrique vs asymétrique, le socle de TLS
- [[13-crypto-cle-publique]] — certificats, PKI, clés SSH
- [[08-reseau-analyse-trafic]] — capturer, et voir ce que le chiffrement laisse fuiter
- [[16-web-fondamentaux]] — HTTPS, HSTS, en-têtes de sécurité
- Fiche salle : [[../salles/networking-secure-protocols]]
