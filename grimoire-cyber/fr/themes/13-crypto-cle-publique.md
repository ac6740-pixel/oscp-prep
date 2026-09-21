---
titre: "Cryptographie — Clé publique, signatures et PGP"
theme: "Cryptographie"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Public Key Cryptography Basics"
tags: [crypto, rsa, diffie-hellman, asymetrique, signature, certificat, pgp, gpg, ssh]
maj: 2026-09-20
---

# Cryptographie — Clé publique, signatures et PGP

> **En une phrase.** La cryptographie à clé publique (asymétrique) résout deux problèmes que
> le symétrique ne peut pas : **échanger un secret sans se rencontrer** et **prouver une
> identité**. C'est ce qui rend possibles HTTPS, SSH, les certificats, la signature de code et
> le mail chiffré — toute la confiance numérique repose dessus.

**Analogie directrice.** Reprends le cadenas du chapitre 12. La clé publique est le **cadenas
ouvert** distribué à tous ; la clé privée est la **seule clé** qui l'ouvre. Deux usages
opposés en découlent : si **on chiffre** avec ta clé publique, seul toi lis (confidentialité) ;
si **tu chiffres** avec ta clé privée, tous vérifient que ça vient de toi (signature). Le même
couple de clés sert au secret **et** à la preuve — selon le sens où on l'utilise.

---

## 1. Le principe directionnel

Une paire de clés, deux directions, deux garanties :

| On utilise… | Résultat | Garantie |
|---|---|---|
| La clé **publique** du destinataire pour chiffrer | Lui seul déchiffre (clé privée) | **Confidentialité** |
| Sa **propre** clé privée pour signer | Tous vérifient avec la clé publique | **Authenticité + intégrité** |

> **Le déclic à avoir.** Confidentialité et signature sont le **même mécanisme parcouru en
> sens inverse**. Chiffrer *pour* quelqu'un = sa clé publique. Signer *en tant que* soi = sa
> clé privée. Retenir cette symétrie évite toute confusion pour le reste de la cryptographie
> appliquée.

---

## 2. RSA — le pilier historique

**RSA** (Rivest-Shamir-Adleman, 1977) est l'algorithme asymétrique le plus connu. Sa sécurité
repose sur un fait mathématique du chapitre 12 : **multiplier deux grands nombres premiers est
facile, retrouver ces facteurs est quasi impossible**.

```
On choisit deux grands premiers p et q (secrets).
n = p × q  est public (facile à calculer).
Retrouver p et q à partir de n seul = infaisable pour de grands nombres.
→ n fait partie de la clé publique ; p et q sont au cœur de la clé privée.
```

> **Penser comme un agent — quand RSA tombe.** On ne casse pas RSA correctement implémenté.
> Mais on gagne quand :
> - **La clé est trop courte** (512, 1024 bits) : factorisable avec assez de puissance.
> - **Les nombres premiers sont mal choisis** (trop proches, réutilisés entre clés) : des
>   outils comme **RsaCtfTool** exploitent des dizaines de ces faiblesses.
> - **La clé privée fuite** (un `id_rsa` mal protégé, un dépôt Git) : plus rien à casser.
>
> En CTF comme en réel, RSA se casse par ses **paramètres**, pas par les maths.

---

## 3. Diffie-Hellman — se mettre d'accord sur un secret en public

**Diffie-Hellman (DH)** résout un miracle apparent : deux personnes établissent une **clé
secrète commune** en échangeant des messages **sur un canal public**, sans jamais transmettre
la clé elle-même.

**Analogie des peintures.** Alice et Bob veulent une couleur secrète commune. Ils conviennent
publiquement d'une couleur de base (jaune). Chacun y mélange **sa** couleur secrète et
s'échange le mélange (au vu de tous). Puis chacun rajoute **sa** couleur secrète au mélange
reçu. Résultat : les deux obtiennent la **même** couleur finale — qu'un espion, voyant les
mélanges publics, ne peut pas reconstituer, car « démélanger » une peinture est impossible.

> **Le rôle de DH.** C'est précisément l'échange de clé au cœur de TLS et SSH : établir la
> **clé de session symétrique** (chapitre 12) sans jamais l'exposer. DH assure aussi la
> *forward secrecy* : même si la clé privée fuite plus tard, les sessions passées restent
> protégées.

---

## 4. Signatures numériques et certificats

Une **signature numérique** prouve **qui** a écrit un message et qu'il n'a **pas été
modifié** :

```
1. On hache le message (empreinte — chapitre 14).
2. On chiffre cette empreinte avec SA clé PRIVÉE → c'est la signature.
3. Le destinataire déchiffre la signature avec la clé PUBLIQUE de l'expéditeur,
   recalcule l'empreinte du message reçu, et compare.
   → Identiques = authentique et intact. Différentes = falsifié ou usurpé.
```

Un **certificat** est une clé publique **plus** une identité, le tout **signé par une autorité
de confiance** (CA). C'est ce que présente un serveur HTTPS ([[07-reseau-protocoles-securises]])
pour prouver « je suis bien votre-banque.com ». La chaîne de confiance remonte jusqu'à des CA
racines que ton système croit sur parole.

> **Penser comme un agent — attaquer la confiance, pas la signature.** On ne forge pas une
> signature RSA. On attaque la **chaîne de confiance** : un certificat **auto-signé** accepté
> par un utilisateur qui clique « continuer » ; une **CA compromise** qui signe de faux
> certificats ; un binaire malveillant **signé avec un certificat volé** pour paraître
> légitime (technique de groupes avancés). La signature est solide ; c'est la *confiance
> accordée* qui se manipule.

---

## 5. SSH et les clés — la crypto que tu utilises tous les jours

SSH ([[02-linux-utilisateurs-processus]], [[07-reseau-protocoles-securises]]) illustre tout ce
chapitre. L'authentification par clé remplace le mot de passe :

```bash
ssh-keygen -t ed25519          # générer une paire (privée id_ed25519 + publique .pub)
# La clé PUBLIQUE va dans ~/.ssh/authorized_keys sur le serveur.
# La clé PRIVÉE reste chez toi, protégée par chmod 600 (et idéalement une passphrase).
ssh -i id_ed25519 ablo@cible   # s'authentifier avec la clé privée
```

Le serveur défie le client de prouver qu'il possède la clé **privée** correspondant à une clé
**publique** autorisée — sans jamais transmettre la privée. C'est de l'asymétrique pur.

> **Penser comme un agent.** Une clé privée SSH (`id_rsa`) volée = un accès sans mot de passe,
> réutilisable. On les cherche partout après un accès : `~/.ssh/`, sauvegardes, dépôts Git,
> `history`. Une clé **protégée par passphrase** oblige, elle, à casser cette passphrase
> (`ssh2john` + John, voir [[15-crypto-cassage-mots-de-passe]]). Et déposer **sa** clé
> publique dans un `authorized_keys` = persistance (chapitre 02).

---

## 6. PGP / GPG — chiffrer et signer ses fichiers et mails

**PGP** (*Pretty Good Privacy*) et son implémentation libre **GPG** appliquent
l'asymétrique au mail et aux fichiers : chiffrer *pour* un destinataire, signer *en tant que*
soi.

```bash
gpg --gen-key                          # générer sa paire de clés
gpg --encrypt --recipient bob fichier  # chiffrer POUR bob (sa clé publique)
gpg --decrypt fichier.gpg              # déchiffrer avec SA clé privée
gpg --sign fichier                     # signer avec SA clé privée
gpg --verify fichier.sig               # vérifier une signature
```

> **Penser comme un agent.** En CTF/forensique, on croise des fichiers ou messages chiffrés en
> GPG : la question devient « où est la **clé privée**, et est-elle protégée par une passphrase
> cassable ? ». La sécurité du GPG se réduit alors à la protection de la clé privée — encore
> le principe du chapitre 12 : la crypto est solide, on attaque la clé mal rangée.

---

## 7. Désobéir

- **On te dit « ce certificat garantit l'identité du site ».** Il la garantit *si* la chaîne
  de confiance tient. Un auto-signé accepté, une CA défaillante, un certificat volé : l'identité
  n'est prouvée que jusqu'au maillon de confiance le plus faible.
- **On te dit « RSA 2048 est incassable ».** L'algorithme, oui. Mais des premiers mal générés,
  une clé réutilisée, un padding faible, une clé privée qui fuite : on gagne sans jamais
  factoriser. On attaque l'implémentation.
- **On te dit « la clé privée ne quitte jamais la machine ».** Sauf qu'elle est dans un
  fichier, souvent mal protégé (`chmod` trop ouvert), parfois dans une sauvegarde ou un dépôt.
  « Ne quitte jamais » est une intention, pas un fait vérifié.
- **On te dit « ce binaire est signé, donc sûr ».** Signé ≠ bienveillant : une signature volée
  ou une CA laxiste rend un malware « de confiance ». La signature prouve l'origine, pas
  l'innocence.

> **Principe.** L'asymétrique bâtit toute la confiance numérique sur une hypothèse : *la clé
> privée reste privée, et l'autorité qui signe est honnête*. L'agent n'attaque pas les
> mathématiques — il attaque ces deux hypothèses : la clé qui a fuité, l'autorité qui a
> failli, l'utilisateur qui a cliqué « continuer ». La confiance est un maillon, et tout
> maillon se teste.

---

## À retenir

1. **Une paire, deux sens** : chiffrer avec la clé **publique** (secret) ; signer avec la clé
   **privée** (preuve).
2. **RSA** repose sur la difficulté de factoriser ; il tombe par ses **paramètres**, pas par
   les maths.
3. **Diffie-Hellman** : établir une clé commune sur un canal public (le cœur de TLS/SSH).
4. **Signature** = empreinte chiffrée avec la clé privée ; **certificat** = clé publique +
   identité signée par une CA.
5. **On attaque la chaîne de confiance**, pas la signature : auto-signé, CA compromise,
   certificat volé.
6. **Clé privée SSH volée** = accès sans mot de passe ; **clé à passphrase** = à casser.
7. **PGP/GPG** : la sécurité se réduit à la protection de la clé privée.

---

## Voir aussi

- [[12-crypto-bases]] — symétrique vs asymétrique, modulo, le socle
- [[14-crypto-hachage]] — l'empreinte au cœur des signatures
- [[15-crypto-cassage-mots-de-passe]] — casser une passphrase de clé (`ssh2john`)
- [[07-reseau-protocoles-securises]] — TLS, certificats, SSH en usage réel
- Fiche salle : [[../salles/public-key-cryptography-basics]]
