---
title: "Web — Enumeration (Gobuster, SQLMap, ToolsRus)"
theme: "Web & Offensive"
level: "Intermediate"
language: en
related_rooms:
  - "Gobuster: The Basics"
  - "SQLMap: The Basics"
  - "ToolsRus"
tags: [web, enumeration, gobuster, ffuf, sqlmap, nikto, vhost, subdomains, fuzzing]
updated: 2026-09-20
---

# Web — Enumeration (Gobuster, SQLMap, ToolsRus)

> **In one sentence.** A web server only exposes the part the developer chose to show.
> **Web enumeration** is discovering all the **rest**: hidden directories, admin pages, forgotten
> subdomains, backup files, API endpoints — then automating the exploitation of what you find. It
> is the web extension of Nmap (chapter 09): you can only attack what you first discovered.

**Guiding analogy.** A web application is a huge building where you were only shown the lobby.
Enumeration is trying **every door handle**: the service corridors (`/admin`), the storerooms
(`/backup`, `/.git`), the annex wings (the `dev.`, `staging.` subdomains). Most are locked or
absent — but you only need **one** forgotten open door.

---

## 1. Directory fuzzing — Gobuster and ffuf

The principle: **try thousands of names** of directories and files from a wordlist, and spot those
that exist (via the status code, chapter 16).

```bash
# Gobuster — directory enumeration
gobuster dir -u http://target -w /usr/share/wordlists/dirb/common.txt
gobuster dir -u http://target -w list.txt -x php,txt,html   # test extensions
gobuster dir -u http://target -w list.txt -s 200,301,302    # filter by status code

# ffuf — faster, very flexible (FUZZ marks the position to vary)
ffuf -u http://target/FUZZ -w list.txt
ffuf -u http://target/FUZZ -w list.txt -mc 200,301          # match codes
ffuf -u http://target/FUZZ -w list.txt -fc 404              # filter (hide) 404s
```

> **Think like an operator — read the status codes.** Enumeration does not directly "find" pages:
> it interprets the **responses**. `200` = the page exists and is accessible. `301/302` =
> redirection (often an existing folder). `403` = **it exists but is forbidden** — extremely
> interesting, it reveals a protected zone to bypass. `404` = nothing. You filter the noise
> (`-fc 404`) to see only the real doors. An `/admin` in 403 is an invitation; a `/backup.zip` in
> 200 is a gift.

---

## 2. Subdomains and vhosts

One IP often hosts **several sites** (*virtual hosts*), and a domain often hides **subdomains** not
publicly listed (`dev.`, `admin.`, `vpn.`, `api.`).

```bash
# Subdomain enumeration (via DNS)
gobuster dns -d target.com -w subdomains.txt

# Vhost enumeration (same IP, different Host header)
gobuster vhost -u http://target.com -w subdomains.txt --append-domain
ffuf -u http://target.com -H "Host: FUZZ.target.com" -w list.txt -fs 4242
```

> **Think like an operator — the forgotten subdomain.** The main site (`www.`) is hardened,
> audited, up to date. But `dev.target.com` or `old.target.com` — put online "for now", never taken
> down — often carries an obsolete version, default credentials, a debug console. It is the
> recurring chapter's weak link: you do not attack the armoured facade, you look for the service
> door nobody watches. The **vhost vs DNS** difference: DNS discovers *resolvable* subdomains; vhost
> discovers sites served by the **same IP** based on the `Host` header (chapter 16), even without a
> public DNS entry.

---

## 3. SQLMap — automated SQL injection

**SQLMap** fully automates SQL injection (chapter 18): detection, exploitation, extraction. What
takes hours by hand (especially blind injection) is done in one command.

```bash
# Detect and exploit on a GET parameter
sqlmap -u "http://target/page?id=1"
sqlmap -u "http://target/page?id=1" --dbs             # list the databases
sqlmap -u "http://target/page?id=1" -D shop --tables  # a database's tables
sqlmap -u "http://target/page?id=1" -D shop -T users --dump   # extract a table

# From a captured request (Burp) — handles POST, cookies, headers
sqlmap -r request.txt --dump

# Go further
sqlmap -u "..." --os-shell        # attempt a system shell if privileges allow
```

> **Think like an operator — the power and its trap.** SQLMap tests dozens of techniques (UNION,
> error, boolean and time-based blind) automatically, and exfiltrates character by character without
> you lifting a finger. **But**: it is **loud** (thousands of abnormal requests, an IDS spots it),
> and you must **understand** manual injection (chapter 18) to use it well — knowing which parameter
> to target, reading what it finds, recognising a false positive. The tool speeds up; it does not
> replace understanding. A beginner running SQLMap at random misses the point; an operator who first
> confirmed the injection by hand steers it precisely.

---

## 4. Web scanners — Nikto and the ToolsRus reflex

**Web vulnerability scanners** sift a site through thousands of known tests: dangerous files,
vulnerable versions, misconfigurations.

```bash
nikto -h http://target                # classic web vulnerability scan
nikto -h http://target -p 80,443,8080 # several ports
whatweb http://target                 # identify technologies (CMS, server, languages)
wpscan --url http://target            # WordPress-specialised
```

> **Think like an operator — the typical web enumeration chain.** The order of a web engagement:
> 1. **Nmap** spots the web ports (chapter 09) → `whatweb` identifies the technologies.
> 2. **Gobuster/ffuf** discovers directories and subdomains.
> 3. **Nikto** flags known vulnerabilities and files.
> 4. You manually inspect the interesting points in **Burp** (chapter 19).
> 5. **SQLMap/Hydra** exploit the injections and forms found.
>
> Each tool refines the previous one, exactly like Nmap's layered logic. The "ToolsRus" room
> illustrates this chaining of tools from recon to exploitation.

---

## 5. Form brute force — Hydra web

Recall from chapter 15: **Hydra** also attacks web login forms. The difficulty is correctly
describing the form and the **failure message**:

```bash
hydra -l admin -P rockyou.txt target.com http-post-form \
  "/login:username=^USER^&password=^PASS^:Invalid credentials"
#   └─ path ─┘└──────── request body ────────┘└── failure message ──┘
```

The failure message (`Invalid credentials`) tells Hydra how to recognise a **wrong** attempt —
hence, by elimination, the right one. You first capture the real request in Burp to learn the exact
field names.

---

## 6. Disobey

- **You are told "the site only has a home page".** Gobuster finds `/admin`, `/backup`, `/.git`,
  `/api` that nothing linked from the home page. What is not *linked* is not *absent*: it is just
  unannounced.
- **You are told "this directory is forbidden" (403).** The ban confirms **existence**. You bypass:
  case variations, URL encoding, `/admin/` vs `/admin`, `X-Forwarded-For` headers. The 403 is a "no
  entry" sign on a very real door.
- **You are told "there's only www.target.com".** Subdomains and vhosts reveal `dev.`, `staging.`,
  `old.` — often the real breach. The public site is only the part shown.
- **You are told "this database is protected by the application".** SQLMap talks to the database
  **through** the vulnerable parameter. The app's protection is worth nothing if any parameter leaks
  into the SQL.

> **Principle.** Web enumeration rests on an asymmetry: the developer shows only what they want, but
> **the server answers everything it is asked**. Every `/admin` in 403, every forgotten `dev.`,
> every injectable `?id=` is something the site did not announce but exists. The operator does not
> settle for the provided map; they try every handle. An application's real surface is always far
> larger than its **displayed** surface — and it is in that gap that the flaw lives.

---

## Key takeaways

1. **Enumerate before exploiting**: discover directories, subdomains, hidden endpoints.
2. **Gobuster/ffuf**: directory fuzzing; read the codes (403 = exists but forbidden).
3. **Subdomains/vhosts**: `dev.`/`old.`/`staging.` = the forgotten weak link.
4. **SQLMap** automates injection (chapter 18) — powerful but loud, to steer with understanding.
5. **Nikto/whatweb/wpscan**: identify technologies and known vulnerabilities.
6. **Hydra http-post-form**: form brute force (describe the failure message well).
7. The **real** surface always exceeds the **displayed** surface; you try every door.

---

## See also

- [[09-networking-nmap]] — the network recon that precedes web enumeration
- [[16-web-fundamentals]] — status codes, Host header (vhosts)
- [[18-web-sql-injection]] — the injection SQLMap automates
- [[19-web-burp-suite]] — capturing the request for SQLMap/Hydra
- [[15-crypto-password-cracking]] — Hydra and wordlists
- Room notes: [[../rooms/gobuster-the-basics]], [[../rooms/sqlmap-the-basics]], [[../rooms/toolsrus]]
