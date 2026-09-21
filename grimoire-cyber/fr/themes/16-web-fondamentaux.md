---
titre: "Web — Fondamentaux (HTTP, requêtes, en-têtes)"
theme: "Web & offensif"
niveau: "Fondamental → Intermédiaire"
langue: fr
salles_liees:
  - "Web Application Basics"
tags: [web, http, url, requete, en-tetes, cookies, session, methodes, status]
maj: 2026-09-20
---

# Web — Fondamentaux (HTTP, requêtes, en-têtes)

> **En une phrase.** Le web est la plus grande surface d'attaque du monde : chaque site est
> une application exposée à Internet, faite de code, de bases de données et de confiance mal
> placée. Comprendre **comment un navigateur parle à un serveur** — les requêtes, les
> en-têtes, les cookies — c'est comprendre où et comment on injecte, on détourne, on
> contourne.

**Analogie directrice.** Une application web est un **restaurant**. Le *front end* (HTML, CSS,
JavaScript) est la salle : ce que le client voit, la carte, la décoration. Le *back end*
(serveur, base de données) est la cuisine : là où l'on prépare vraiment, invisible du client.
Le protocole **HTTP** est le serveur (au sens humain) qui porte les commandes de la salle vers
la cuisine et rapporte les plats. L'attaquant, lui, se demande toujours : **que se passe-t-il
en cuisine quand j'envoie une commande impossible ?**

---

## 1. Front end vs back end — les deux moitiés

| | Front end (côté client) | Back end (côté serveur) |
|---|---|---|
| Où s'exécute-t-il ? | Dans **ton navigateur** | Sur le **serveur** distant |
| Langages | HTML, CSS, **JavaScript** | PHP, Python, Node, Java, bases SQL |
| Sous ton contrôle ? | **Oui, totalement** | Non (mais on l'atteint via les requêtes) |
| Rôle | Affichage, interactions, validation « de confort » | Logique réelle, données, authentification |

> **Le principe qui gouverne tout le web offensif.** Le front end s'exécute **sur ta machine**
> — donc tu le contrôles entièrement : tu peux le lire, le modifier, l'ignorer. Toute
> « sécurité » implémentée côté client (une validation JavaScript, un bouton grisé, un champ
> masqué) n'est qu'une **suggestion pour l'utilisateur docile**. Le seul contrôle qui compte
> est **côté serveur**. C'est la source de la moitié des failles web : des développeurs qui
> font confiance à ce que le navigateur leur renvoie. Développé dans [[17-web-javascript]].

---

## 2. L'anatomie d'une URL

```
https://user:pass@www.exemple.com:443/chemin/page?id=42&tri=nom#section
└─┬─┘   └───┬───┘ └──────┬───────┘ └┬┘└────┬────┘ └──────┬──────┘└──┬──┘
schéma  identifiants    hôte      port  chemin        requête    fragment
```

| Composant | Rôle | Intérêt pour l'agent |
|---|---|---|
| **Schéma** | `http` / `https` | En clair vs chiffré |
| **Hôte** | Le domaine ou l'IP | La cible |
| **Port** | Défaut 80/443 | Un service peut écouter ailleurs |
| **Chemin** | La ressource demandée | Répertoires cachés, endpoints (chapitre 20) |
| **Requête** (*query*) | `?clé=valeur` | **Les paramètres à manipuler** (injection !) |
| **Fragment** | `#section` | Côté client uniquement (jamais envoyé au serveur) |

> **Penser comme un agent — les paramètres sont la porte.** Tout ce qui suit le `?`
> (`?id=42`, `?page=accueil`, `?file=doc.pdf`) est une **entrée utilisateur** que le serveur
> traite. C'est là qu'on injecte : `?id=42'` (injection SQL), `?file=../../etc/passwd`
> (traversée de chemin), `?url=http://169.254.169.254/` (SSRF, chapitre 11). Le premier
> réflexe sur une URL : « quels paramètres puis-je manipuler ? ».

---

## 3. HTTP — la conversation requête/réponse

HTTP fonctionne en **cycle requête → réponse** : le client demande, le serveur répond. Chaque
échange est indépendant (HTTP est *sans état* — d'où les cookies, §5).

**Une requête HTTP :**

```http
POST /login HTTP/1.1
Host: www.exemple.com
User-Agent: Mozilla/5.0
Cookie: session=abc123
Content-Type: application/x-www-form-urlencoded
Content-Length: 29

username=ablo&password=secret
└──────── corps (body) ────────┘
```

**Une réponse HTTP :**

```http
HTTP/1.1 200 OK
Server: nginx/1.18.0
Set-Cookie: session=xyz789; HttpOnly
Content-Type: text/html

<html>...</html>
```

---

## 4. Les méthodes HTTP

| Méthode | Rôle | Analogie restaurant |
|---|---|---|
| **GET** | Récupérer une ressource (paramètres dans l'URL) | Consulter la carte |
| **POST** | Envoyer des données (dans le corps) | Passer commande |
| **PUT** | Créer/remplacer une ressource | Imposer un plat au menu |
| **DELETE** | Supprimer une ressource | Retirer un plat |
| **PATCH** | Modifier partiellement | Modifier un plat |
| **HEAD** | Comme GET mais sans le corps (juste les en-têtes) | Demander l'addition sans les plats |
| **OPTIONS** | Quelles méthodes sont autorisées ? | Demander ce qui est possible |

> **Penser comme un agent — les méthodes oubliées.** Un développeur protège souvent le GET et
> le POST visibles, mais oublie que `PUT` ou `DELETE` restent **activés** sur le serveur. Un
> `OPTIONS` révèle les méthodes acceptées ; un `PUT` autorisé peut permettre de **téléverser un
> web shell** (chapitre 10). Ne jamais supposer que seules les méthodes utilisées par
> l'interface sont disponibles — le serveur en accepte souvent d'autres.

---

## 5. Cookies et sessions — l'état par-dessus le sans-état

HTTP ne se souvient de rien entre deux requêtes. Pour te reconnaître après connexion, le
serveur t'attribue un **cookie de session** (via `Set-Cookie`), que ton navigateur renvoie à
chaque requête (`Cookie:`). Ce cookie **est** ta preuve d'identité.

> **Penser comme un agent — voler ou forger la session.** Puisque le cookie de session prouve
> l'identité, s'en emparer = se faire passer pour la victime **sans mot de passe** (*session
> hijacking*). Les vecteurs :
> - **XSS** (chapitre 17) pour voler le cookie via JavaScript — sauf si le cookie est
>   `HttpOnly` (inaccessible au JS).
> - **Interception** en clair (HTTP) ou MITM.
> - **Cookies prévisibles** ou mal signés qu'on **forge** (un `role=user` qu'on passe à
>   `role=admin`).
>
> Les attributs `HttpOnly` (invisible au JS), `Secure` (HTTPS seulement) et `SameSite`
> (anti-CSRF) sont les défenses — leur absence est une faille.

---

## 6. Les codes de statut

Le serveur résume le sort de chaque requête par un code à trois chiffres :

| Classe | Signification | Exemples parlants |
|---|---|---|
| **1xx** | Information | 101 Switching Protocols |
| **2xx** | Succès | **200** OK, 201 Created |
| **3xx** | Redirection | 301/302 Redirect |
| **4xx** | Erreur **client** | **401** Non authentifié, **403** Interdit, **404** Absent |
| **5xx** | Erreur **serveur** | **500** Erreur interne |

> **Penser comme un agent — lire entre les codes.** Les codes sont une fuite d'information. Un
> **403** (interdit) sur une page dit « ça existe, mais tu n'y as pas droit » — bien plus
> intéressant qu'un **404** (« n'existe pas »). Différencier 401/403/404 pendant une
> énumération (chapitre 20) révèle ce qui existe et ce qui est protégé. Un **500** provoqué par
> une entrée bizarre (`?id=42'`) trahit souvent une **erreur SQL** non gérée — un signal
> d'injection (chapitre 18).

---

## 7. Les en-têtes de sécurité

Le serveur peut envoyer des **en-têtes** qui durcissent le navigateur. Leur **absence** est
autant d'occasions pour l'attaquant :

| En-tête | Protège contre | Son absence permet |
|---|---|---|
| `Content-Security-Policy` (CSP) | XSS, injection de scripts | Injection de JS plus facile |
| `Strict-Transport-Security` (HSTS) | Déclassement HTTP (SSL stripping) | Forcer la victime en HTTP clair |
| `X-Frame-Options` | Clickjacking | Piéger la victime dans une iframe |
| `X-Content-Type-Options` | MIME sniffing | Faire exécuter un fichier déguisé |
| `Set-Cookie: HttpOnly; Secure` | Vol de cookie | Voler la session via XSS |

> **Penser comme un agent — l'audit des en-têtes.** Le premier coup d'œil sur une cible web
> inclut ses en-têtes de réponse (via `curl -I`, Burp, ou les outils du navigateur). Chaque
> en-tête **manquant** est une porte entrouverte : pas de CSP = XSS facilitée, pas de HSTS =
> SSL stripping possible, cookie sans `HttpOnly` = vol par XSS. La configuration des en-têtes
> raconte la maturité sécurité du site.

---

## 8. Désobéir

- **On te dit « ce champ n'accepte que des chiffres ».** C'est une validation **côté client**.
  Le serveur reçoit ce que *tu* envoies : intercepte la requête (Burp, chapitre 19) et mets des
  lettres, du SQL, ce que tu veux. Le vrai contrôle est ailleurs que là où on te l'a montré.
- **On te dit « ce paramètre n'est pas censé être modifié ».** Tout ce qui transite par l'URL
  ou le corps est modifiable : `?id=42` devient `?id=43` (accès à la donnée d'un autre —
  *IDOR*), `role=user` devient `role=admin`. Le serveur doit re-vérifier ; souvent il ne le
  fait pas.
- **On te dit « le bouton Supprimer n'apparaît que pour les admins ».** Le bouton est masqué
  côté client, mais la **requête** `DELETE /article/5` existe toujours. On l'envoie
  directement, sans le bouton.
- **On te dit « cette page est protégée par mot de passe ».** Peut-être la page — mais l'**API**
  qu'elle appelle (`/api/users`) est peut-être ouverte. On saute l'interface et on parle
  directement au back end.

> **Principe.** Le web repose sur une confiance systématiquement mal placée : le serveur croit
> ce que le navigateur lui envoie, alors que le navigateur est **entièrement sous le contrôle
> de l'agent**. Chaque validation côté client, chaque bouton masqué, chaque paramètre « caché »
> est une hypothèse sur le comportement de l'utilisateur. L'agent n'est pas cet utilisateur : il
> forge ses propres requêtes. Le web offensif, c'est parler au serveur **directement**, sans
> passer par la salle que le développeur a décorée pour toi.

---

## À retenir

1. **Front end = ta machine** (contrôlable) ; **back end = serveur** (le vrai contrôle).
2. **La sécurité côté client n'existe pas** : seul le serveur peut valider.
3. **Les paramètres après `?`** sont la porte d'injection (SQL, LFI, SSRF).
4. **Méthodes** : GET/POST visibles, mais PUT/DELETE souvent oubliés et actifs.
5. **Le cookie de session EST l'identité** : le voler (XSS) ou le forger = usurpation.
6. **Codes de statut** : 403 (existe, interdit) ≠ 404 (absent) ; 500 = signal d'injection.
7. **En-têtes de sécurité manquants** = autant de portes (CSP, HSTS, HttpOnly).

---

## Voir aussi

- [[17-web-javascript]] — le code côté client et pourquoi on ne lui fait pas confiance
- [[18-web-sql-injection]] — injecter dans les paramètres
- [[19-web-burp-suite]] — intercepter et forger les requêtes
- [[20-web-enumeration]] — découvrir chemins, sous-domaines, endpoints
- [[21-owasp-top-10]] — la classification des failles web
- [[07-reseau-protocoles-securises]] — HTTPS, HSTS en profondeur
- Fiche salle : [[../salles/web-application-basics]]
