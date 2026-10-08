---
titre: "Salle — Networking Secure Protocols"
type: salle
module: "Réseau"
langue: fr
themes: [07-reseau-protocoles-securises, 08-reseau-analyse-trafic, 13-crypto-cle-publique]
maj: 2026-10-01
---

# Salle — Networking Secure Protocols

> **Parcours :** Cyber Security 101 · **Module :** Réseau

## Objectif

Comprendre comment on sécurise les protocoles : TLS, HTTPS, SSH, SFTP/FTPS et VPN.

## Notions clés

- **TLS** : chiffrement, intégrité et authentification du serveur par certificat
- HTTPS, SMTPS, POP3S, IMAPS : la version protégée par TLS des protocoles en clair
- **SSH** : administration distante chiffrée
- **SFTP** (sur SSH) vs **FTPS** (FTP sur TLS)
- Le **VPN** : un tunnel chiffré entre deux réseaux
- Déchiffrer du trafic TLS dans Wireshark à l'aide d'un fichier de clés de session

## Le réflexe à retenir

> Le chiffrement protège le transport, pas le contenu une fois arrivé : un site en HTTPS peut très bien être malveillant.

## Pour approfondir

- [[../themes/07-reseau-protocoles-securises]] — TLS, SSH, VPN
- [[../themes/08-reseau-analyse-trafic]] — déchiffrement dans Wireshark
- [[../themes/13-crypto-cle-publique]] — certificats
