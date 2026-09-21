---
titre: "Web — Énumération (Gobuster, SQLMap, ToolsRus)"
theme: "Web & offensif"
niveau: "Intermédiaire"
langue: fr
salles_liees:
  - "Gobuster: The Basics"
  - "SQLMap: The Basics"
  - "ToolsRus"
tags: [web, enumeration, gobuster, ffuf, sqlmap, nikto, vhost, sous-domaines, fuzzing]
maj: 2026-09-20
---

# Web — Énumération (Gobuster, SQLMap, ToolsRus)

> **En une phrase.** Un serveur web n'expose que la partie que le développeur a bien voulu
> montrer. L'**énumération web** consiste à découvrir tout le **reste** : répertoires cachés,
> pages d'admin, sous-domaines oubliés, fichiers de sauvegarde, endpoints d'API — puis à
> automatiser l'exploitation de ce qu'on y trouve. C'est le prolongement web de Nmap (chapitre
> 09) : on ne peut attaquer que ce qu'on a d'abord découvert.

**Analogie directrice.** Une application web est un immense bâtiment dont on ne t'a montré que le
hall. L'énumération, c'est essayer **toutes les poignées de porte** : les couloirs de service
(`/admin`), les débarras (`/backup`, `/.git`), les ailes annexes (les sous-domaines `dev.`,
`staging.`). La plupart sont verrouillées ou absentes — mais il suffit d'**une** porte oubliée
ouverte.

---

## 1. Le fuzzing de répertoires — Gobuster et ffuf

Le principe : **essayer des milliers de noms** de répertoires et de fichiers depuis un
dictionnaire, et repérer ceux qui existent (via le code de statut, chapitre 16).

```bash
# Gobuster — énumération de répertoires
gobuster dir -u http://cible -w /usr/share/wordlists/dirb/common.txt
gobuster dir -u http://cible -w liste.txt -x php,txt,html   # tester des extensions
gobuster dir -u http://cible -w liste.txt -s 200,301,302    # filtrer par code de statut

# ffuf — plus rapide, très flexible (le FUZZ marque la position à varier)
ffuf -u http://cible/FUZZ -w liste.txt
ffuf -u http://cible/FUZZ -w liste.txt -mc 200,301          # match codes
ffuf -u http://cible/FUZZ -w liste.txt -fc 404              # filtrer (cacher) les 404
```

> **Penser comme un agent — lire les codes de statut.** L'énumération ne « trouve » pas
> directement les pages : elle interprète les **réponses**. `200` = la page existe et est
> accessible. `301/302` = redirection (souvent un dossier existant). `403` = **ça existe mais
> c'est interdit** — extrêmement intéressant, ça révèle une zone protégée à contourner. `404` =
> rien. On filtre le bruit (`-fc 404`) pour ne voir que les portes réelles. Un `/admin` en 403 est
> une invitation ; un `/backup.zip` en 200 est un cadeau.

---

## 2. Sous-domaines et vhosts

Une même IP héberge souvent **plusieurs sites** (*virtual hosts*), et un domaine cache souvent des
**sous-domaines** non listés publiquement (`dev.`, `admin.`, `vpn.`, `api.`).

```bash
# Énumération de sous-domaines (via DNS)
gobuster dns -d cible.com -w sous-domaines.txt

# Énumération de vhosts (même IP, en-tête Host différent)
gobuster vhost -u http://cible.com -w sous-domaines.txt --append-domain
ffuf -u http://cible.com -H "Host: FUZZ.cible.com" -w liste.txt -fs 4242
```

> **Penser comme un agent — le sous-domaine oublié.** Le site principal (`www.`) est durci,
> audité, à jour. Mais `dev.cible.com` ou `old.cible.com` — mis en ligne « en attendant », jamais
> retiré — traîne souvent une version obsolète, des identifiants par défaut, une console de debug.
> C'est le maillon faible du chapitre récurrent : on n'attaque pas la façade blindée, on cherche la
> porte de service que personne ne surveille. La différence **vhost vs DNS** : le DNS découvre des
> sous-domaines *résolvables* ; le vhost découvre des sites servis par la **même IP** selon
> l'en-tête `Host` (chapitre 16), même sans entrée DNS publique.

---

## 3. SQLMap — l'injection SQL automatisée

**SQLMap** automatise entièrement l'injection SQL (chapitre 18) : détection, exploitation,
extraction. Ce qui prend des heures à la main (surtout l'injection aveugle) se fait en une
commande.

```bash
# Détecter et exploiter sur un paramètre GET
sqlmap -u "http://cible/page?id=1"
sqlmap -u "http://cible/page?id=1" --dbs             # lister les bases
sqlmap -u "http://cible/page?id=1" -D boutique --tables   # les tables d'une base
sqlmap -u "http://cible/page?id=1" -D boutique -T users --dump   # extraire une table

# À partir d'une requête capturée (Burp) — gère POST, cookies, en-têtes
sqlmap -r requete.txt --dump

# Aller plus loin
sqlmap -u "..." --os-shell        # tenter un shell système si les privilèges le permettent
```

> **Penser comme un agent — la puissance et son piège.** SQLMap teste des dizaines de techniques
> (UNION, error, blind booléenne et temporelle) automatiquement, et exfiltre caractère par
> caractère sans qu'on lève le petit doigt. **Mais** : il est **bruyant** (des milliers de
> requêtes anormales, un IDS le repère), et il faut **comprendre** l'injection manuelle (chapitre
> 18) pour l'utiliser à bon escient — savoir quel paramètre viser, lire ce qu'il trouve,
> reconnaître un faux positif. L'outil accélère ; il ne remplace pas la compréhension. Un débutant
> qui lance SQLMap au hasard passe à côté ; un agent qui a d'abord confirmé l'injection à la main
> le dirige avec précision.

---

## 4. Scanners web — Nikto et le réflexe ToolsRus

Les **scanners de vulnérabilités web** passent un site au crible de milliers de tests connus :
fichiers dangereux, versions vulnérables, mauvaises configurations.

```bash
nikto -h http://cible                # scan de vulnérabilités web classique
nikto -h http://cible -p 80,443,8080 # plusieurs ports
whatweb http://cible                 # identifier les technologies (CMS, serveur, langages)
wpscan --url http://cible            # spécialisé WordPress
```

> **Penser comme un agent — la chaîne d'énumération web type.** L'ordre d'un engagement web :
> 1. **Nmap** repère les ports web (chapitre 09) → `whatweb` identifie les technologies.
> 2. **Gobuster/ffuf** découvre répertoires et sous-domaines.
> 3. **Nikto** signale les vulnérabilités et fichiers connus.
> 4. On inspecte à la main les points intéressants dans **Burp** (chapitre 19).
> 5. **SQLMap/Hydra** exploitent les injections et formulaires trouvés.
>
> Chaque outil affine le précédent, exactement comme la logique en couches de Nmap. La salle
> « ToolsRus » illustre cet enchaînement d'outils du repérage à l'exploitation.

---

## 5. Force brute des formulaires — Hydra web

Rappel du chapitre 15 : **Hydra** attaque aussi les formulaires de connexion web. La difficulté
est de décrire correctement le formulaire et le **message d'échec** :

```bash
hydra -l admin -P rockyou.txt cible.com http-post-form \
  "/login:username=^USER^&password=^PASS^:Invalid credentials"
#   └─ chemin ─┘└──────── corps de la requête ────────┘└── message d'échec ──┘
```

Le message d'échec (`Invalid credentials`) dit à Hydra comment reconnaître un **mauvais** essai —
donc, par élimination, le bon. On capture d'abord la vraie requête dans Burp pour connaître les
noms exacts des champs.

---

## 6. Désobéir

- **On te dit « le site n'a qu'une page d'accueil ».** Gobuster trouve `/admin`, `/backup`,
  `/.git`, `/api` que rien ne liait depuis l'accueil. Ce qui n'est pas *lié* n'est pas *absent* :
  c'est juste non annoncé.
- **On te dit « ce répertoire est interdit » (403).** L'interdiction confirme l'**existence**. On
  contourne : variations de casse, encodage d'URL, `/admin/` vs `/admin`, en-têtes
  `X-Forwarded-For`. Le 403 est un panneau « défense d'entrer » sur une porte bien réelle.
- **On te dit « il n'y a que www.cible.com ».** Les sous-domaines et vhosts révèlent
  `dev.`, `staging.`, `old.` — souvent la vraie brèche. Le site public n'est que la partie
  montrée.
- **On te dit « cette base est protégée par l'application ».** SQLMap parle à la base **à travers**
  le paramètre vulnérable. La protection de l'appli ne vaut que si aucun paramètre ne fuit vers le
  SQL.

> **Principe.** L'énumération web repose sur une asymétrie : le développeur ne montre que ce qu'il
> veut, mais **le serveur répond à tout ce qu'on lui demande**. Chaque `/admin` en 403, chaque
> `dev.` oublié, chaque `?id=` injectable est une chose que le site n'annonçait pas mais qui
> existe. L'agent ne se contente pas de la carte fournie ; il essaie toutes les poignées. La
> surface réelle d'une application est toujours bien plus grande que sa surface **affichée** — et
> c'est dans cet écart que vit la faille.

---

## À retenir

1. **Énumérer avant d'exploiter** : découvrir répertoires, sous-domaines, endpoints cachés.
2. **Gobuster/ffuf** : fuzzing de répertoires ; lire les codes (403 = existe mais interdit).
3. **Sous-domaines/vhosts** : `dev.`/`old.`/`staging.` = le maillon faible oublié.
4. **SQLMap** automatise l'injection (chapitre 18) — puissant mais bruyant, à diriger avec
   compréhension.
5. **Nikto/whatweb/wpscan** : identifier technologies et vulnérabilités connues.
6. **Hydra http-post-form** : force brute des formulaires (bien décrire le message d'échec).
7. La surface **réelle** dépasse toujours la surface **affichée** ; on essaie toutes les portes.

---

## Voir aussi

- [[09-reseau-nmap]] — le repérage réseau qui précède l'énumération web
- [[16-web-fondamentaux]] — codes de statut, en-tête Host (vhosts)
- [[18-web-sql-injection]] — l'injection que SQLMap automatise
- [[19-web-burp-suite]] — capturer la requête pour SQLMap/Hydra
- [[15-crypto-cassage-mots-de-passe]] — Hydra et les dictionnaires
- Fiches salles : [[../salles/gobuster-the-basics]], [[../salles/sqlmap-the-basics]], [[../salles/toolsrus]]
