---
titre: "Cloud — Fondamentaux de sécurité"
theme: "Accès"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Cloud Security Fundamentals"
tags: [cloud, iam, s3, bucket, metadata, imds, ssrf, aws, azure, responsabilite-partagee]
maj: 2026-09-20
---

# Cloud — Fondamentaux de sécurité

> **En une phrase.** Le cloud n'a pas supprimé les serveurs — il les a mis chez quelqu'un
> d'autre, pilotés par des **identités** et des **API**. La surface d'attaque s'est
> déplacée : moins de failles logicielles classiques, beaucoup plus d'**erreurs de
> configuration** (un stockage public, une permission trop large, un service de métadonnées
> bavard). Le cloud punit la négligence à une échelle inédite.

**Analogie directrice.** Un centre de données classique est une maison que tu possèdes : tu
gères tout, murs compris. Le cloud est un immeuble locatif géré par un bailleur (AWS, Azure,
GCP) : il entretient la structure, l'électricité, la sécurité de l'immeuble — mais **ce qui
se passe dans ton appartement, et qui a les clés, c'est toi**. La quasi-totalité des fuites
cloud vient de locataires qui ont laissé leur porte ouverte, pas d'un cambriolage de
l'immeuble.

---

## 1. Les modèles de service — qui gère quoi

Le cloud se décline selon **ce que le fournisseur gère à ta place** :

| Modèle | Le fournisseur gère | Tu gères | Exemple |
|---|---|---|---|
| **IaaS** (Infrastructure) | Matériel, virtualisation, réseau | OS, applis, données | AWS EC2, VM Azure |
| **PaaS** (Plateforme) | + OS, runtime | Applis, données | App Engine, Heroku |
| **SaaS** (Logiciel) | Presque tout | Tes données et accès | Gmail, Microsoft 365 |

**La responsabilité partagée** est LE concept fondateur : plus tu montes vers le SaaS, plus
le fournisseur en fait — mais **la sécurité de tes données et de tes accès reste toujours
ta responsabilité**. « C'est dans le cloud, donc c'est sécurisé » est un contresens : le
bailleur sécurise l'immeuble, jamais le contenu de ton coffre.

---

## 2. IAM — les identités, le vrai périmètre

Dans le cloud, il n'y a plus de mur physique : **l'identité est le périmètre**. L'**IAM**
(*Identity and Access Management*) définit qui (utilisateur, service, machine) peut faire
quoi (les permissions) sur quelles ressources.

| Notion | Rôle |
|---|---|
| **Utilisateur / Rôle** | Une identité humaine, ou une identité endossée par une machine/service |
| **Politique (*policy*)** | Le document qui accorde des permissions |
| **Clé d'accès** | L'équivalent d'un identifiant/mot de passe pour l'API (à ne jamais exposer) |
| **Principe du moindre privilège** | N'accorder que le strict nécessaire — rarement respecté |

> **Penser comme un agent — IAM, la clé du royaume cloud.** Compromettre une identité, c'est
> hériter de toutes ses permissions. Trois pistes récurrentes :
> - **Des clés d'accès exposées** dans un dépôt Git public, un fichier `.env`, une image
>   Docker, un `~/.aws/credentials` — la fuite la plus courante.
> - **Des politiques trop larges** (`"Action": "*"`, `"Resource": "*"`) qui transforment un
>   rôle anodin en administrateur.
> - **L'escalade de privilèges IAM** : un rôle autorisé à modifier des politiques peut
>   s'auto-accorder plus de droits. On énumère avec des outils comme **pacu** (le
>   « Metasploit du cloud ») ou **ScoutSuite**.
>
> Dans le cloud, on ne « pirate » pas un serveur — on **devient** une identité et on utilise
> ses droits légitimes.

---

## 3. Le stockage — les buckets, la fuite reine

Le stockage objet (**S3** chez AWS, *Blob* chez Azure, *Cloud Storage* chez GCP) range des
fichiers dans des **buckets** (seaux). C'est la source numéro un de fuites de données de la
décennie.

> **Penser comme un agent — les buckets publics.** Un bucket mal configuré en **accès
> public** expose tout son contenu à quiconque connaît (ou devine) son nom. Des millions de
> données personnelles ont fuité ainsi. L'énumération est triviale :
> - Deviner ou lister les noms de buckets (`entreprise-backup`, `entreprise-dev`).
> - Tester l'accès anonyme : `aws s3 ls s3://bucket --no-sign-request`.
> - Récupérer : `aws s3 sync s3://bucket . --no-sign-request`.
>
> Le `--no-sign-request` dit « je n'ai aucune identité » — et pourtant le bucket répond. La
> contrainte « il faut être authentifié » n'a jamais été appliquée. C'est le chapitre
> « désobéir » à l'échelle du cloud.

---

## 4. Le réseau cloud

Le réseau se reconstitue en logiciel : **VPC** (réseau privé virtuel), sous-réseaux,
**groupes de sécurité** (les pare-feu du cloud, qui autorisent tel port depuis telle
source). Les mêmes principes que le chapitre 06, mais définis par configuration.

> **Penser comme un agent.** Un **groupe de sécurité trop ouvert** (`0.0.0.0/0` sur le port
> 22 ou 3389) expose SSH/RDP au monde entier — force brute assurée. Des **réseaux internes
> plats** (aucune segmentation) permettent, une fois une machine compromise, d'atteindre
> tout le reste. Le cloud rend le réseau facile à configurer… donc facile à mal configurer.

---

## 5. Le service de métadonnées — le trésor caché

C'est **la** spécificité cloud à connaître par cœur. Chaque instance (VM) peut interroger un
**service de métadonnées** (*IMDS*) à une adresse spéciale, **`169.254.169.254`**, pour
connaître sa configuration — **et récupérer des identifiants temporaires** liés à son rôle
IAM.

```bash
# Depuis une instance AWS : récupérer les identifiants du rôle attaché
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/<role>
# → AccessKeyId, SecretAccessKey, Token : les clés du rôle, servies sans authentification
```

> **Penser comme un agent — SSRF + IMDS, l'enchaînement dévastateur.** L'adresse
> `169.254.169.254` n'exige **aucune authentification** : elle fait confiance à quiconque
> l'interroge *depuis l'instance*. Or une faille **SSRF** (*Server-Side Request Forgery*,
> voir [[21-owasp-top-10]]) permet justement de forcer un serveur web vulnérable à faire une
> requête de son côté. On lui fait donc interroger `169.254.169.254` **à notre place** — et
> il nous renvoie les **identifiants IAM de l'instance**. Une simple SSRF sur une appli web
> devient une prise de contrôle des ressources cloud. C'est l'attaque cloud emblématique
> (à l'origine de la fuite Capital One de 2019). La parade est **IMDSv2** (qui exige un jeton
> préalable) — encore faut-il l'avoir activée.

---

## 6. Penser comme un agent — la chaîne d'attaque cloud

```
1. RECONNAISSANCE   Buckets publics, sous-domaines, clés exposées sur GitHub
2. ACCÈS INITIAL    Clé d'accès fuitée, SSRF → IMDS, appli web vulnérable
3. ÉNUMÉRATION IAM  pacu / ScoutSuite : quelles permissions a mon identité ?
4. ESCALADE         Politique trop large, rôle modifiable → plus de droits
5. MOUVEMENT        Réseau plat, rôles chaînés → d'autres services/comptes
6. EXFILTRATION     Copier les buckets, les bases, les secrets (Secrets Manager)
7. PERSISTANCE      Créer une clé d'accès, un utilisateur IAM discret
```

> **Le fil rouge.** Dans le cloud, l'attaque suit les **identités et les API**, pas les
> ports et les binaires. On ne fait pas un `sudo` — on hérite d'un rôle. On ne pose pas un
> reverse shell — on vole une clé et on parle à l'API depuis chez soi. Le maillon faible
> n'est presque jamais une faille logicielle : c'est une **case de configuration** laissée
> sur « public » ou « tout autoriser ».

---

## 7. Désobéir

- **On te dit « c'est dans le cloud, c'est sécurisé par AWS/Azure ».** Le fournisseur
  sécurise l'infrastructure, **jamais** ta configuration ni tes données. La responsabilité
  partagée est la ligne exacte où finit sa protection et où commence ta négligence.
- **On te dit « ce bucket est privé ».** Vérifie-le vraiment (`--no-sign-request`). Des
  milliers de buckets « privés » répondent à un inconnu. « Privé » est une case, pas une
  garantie — on la teste.
- **On te dit « ce service de métadonnées est interne, inaccessible ».** Une SSRF le rend
  accessible *à travers* une appli vulnérable. L'« interne » n'est protégé que tant que rien
  ne fait le pont — et une faille web est ce pont.
- **On te dit « il faut être authentifié pour accéder à l'API ».** Peut-être — mais les
  identifiants traînent : dans un dépôt Git, une variable d'environnement, une image Docker,
  le service de métadonnées. On ne casse pas l'authentification, on ramasse la clé tombée.

> **Principe.** Le cloud a remplacé le mur par la **configuration** et le mot de passe par
> l'**identité**. Chaque case cochée est une hypothèse de sécurité ; à l'échelle de milliers
> de ressources, il y en a toujours une de travers. L'agent cloud ne cherche pas une faille
> profonde : il cherche la case oubliée, la clé fuitée, le rôle trop puissant. La négligence
> de configuration est la vulnérabilité native du cloud.

---

## À retenir

1. **Responsabilité partagée** : le fournisseur sécurise l'immeuble, toi le contenu et les
   clés.
2. **L'identité est le périmètre** : compromettre une identité = hériter de ses droits.
3. **Buckets publics** = fuite n°1 ; `aws s3 ls s3://... --no-sign-request` pour tester.
4. **`169.254.169.254`** (IMDS) sert des identifiants IAM sans authentification.
5. **SSRF → IMDS** : une faille web devient une prise de contrôle cloud (parade : IMDSv2).
6. **Clés exposées** (Git, `.env`, Docker) : la fuite d'accès la plus courante.
7. On attaque des **API et des identités**, pas des ports — la négligence de config est le
   maillon faible.

---

## Voir aussi

- [[21-owasp-top-10]] — la SSRF et les mauvaises configurations, en profondeur
- [[02-linux-utilisateurs-processus]] — les secrets qui traînent (`.env`, historiques)
- [[06-reseau-modeles-protocoles]] — le réseau que le cloud reconstitue en logiciel
- [[30-principes-securite]] — moindre privilège, défense en profondeur
- Fiche salle : [[../salles/cloud-security-fundamentals]]
