---
title: "Cryptography — Password Cracking (John, hashcat, Hydra)"
theme: "Cryptography"
level: "Intermediate"
language: en
related_rooms:
  - "John the Ripper: The Basics"
  - "Hydra"
tags: [crypto, cracking, john, hashcat, hydra, wordlist, rockyou, brute-force, ntlm, shadow]
updated: 2026-09-20
---

# Cryptography — Password Cracking (John, hashcat, Hydra)

> **In one sentence.** You do not decrypt a hashed password (chapter 14): you **crack** it — by
> hashing millions of candidates until you find the same fingerprint. It is the practical
> culmination of all cryptography: the one-way theory collides with the reality of human
> passwords, weak and predictable.

**Guiding analogy.** Cracking a hashed password is like finding the key that opens a padlock you
only have a photo of: you cannot "reverse" the photo, but you can **try every key** on a keyring
until one opens it. The keyring is the *wordlist*; the trick is that humans almost always pick
their keys from an already-known ring.

---

## 1. Two worlds: offline and online

A founding distinction that dictates the tool and the strategy:

| | **Offline** cracking | **Online** cracking |
|---|---|---|
| On what? | A **stolen hash** (SAM, `/etc/shadow`, DB dump) | A **live service** (SSH, FTP, web form) |
| Tools | **John the Ripper**, **hashcat** | **Hydra**, medusa |
| Speed | Billions of tries/second (limited by your machine) | Slow (limited by network and service) |
| Stealth | **Total**: the target sees nothing | **Loud**: every try is a logged login attempt |
| Limit | You must have the hash first | Account lockout, logging, slowness |

> **The strategic reflex.** If you have the **hash**, crack offline (fast, invisible). If you
> only face a **service**, attack online (slow, loud, lockout risk). Always prefer offline when
> possible: it is faster and triggers no alert.

---

## 2. Wordlists

Modern cracking rests on **wordlists**: lists of probable passwords. The most famous,
**rockyou.txt** (14 million passwords from a real breach), is the universal starting point.

```bash
ls /usr/share/wordlists/           # rockyou.txt, dirb, etc. (Kali)
gunzip /usr/share/wordlists/rockyou.txt.gz   # decompress if needed
wc -l /usr/share/wordlists/rockyou.txt        # ~14 million lines
```

**SecLists** is the reference collection (passwords, usernames, directories).

> **Why wordlists win.** Humans do not pick random passwords: `Password1`, `Summer2024`,
> `companyname123`. A good wordlist, enriched with **rules** (§4), covers the vast majority of
> real passwords. Pure brute force (trying *every* combination) is reserved for very short
> passwords; beyond that, the smart wordlist wins.

---

## 3. John the Ripper — the swiss army knife of cracking

**John** (JtR) cracks a huge variety of hashes, often auto-detecting the format.

```bash
# Dictionary cracking (the most common mode)
john --wordlist=/usr/share/wordlists/rockyou.txt hash.txt

# Specify the format if auto-detection fails
john --format=raw-md5 --wordlist=rockyou.txt hash.txt

# Show already-cracked passwords (stored in john.pot)
john --show hash.txt

# "single" mode: derives candidates from the username (fast, targeted)
john --single hash.txt
```

**Cracking `/etc/shadow` (Linux).** You must first combine `passwd` and `shadow` with
`unshadow`:

```bash
unshadow /etc/passwd /etc/shadow > combined.txt
john --wordlist=rockyou.txt combined.txt
```

**The `*2john` converters** — the real power: they extract a crackable hash from various
formats:

```bash
ssh2john id_rsa > sshhash.txt          # passphrase of an SSH private key
zip2john secret.zip > ziphash.txt      # password of a ZIP archive
office2john doc.docx > offhash.txt     # protected Office document
john --wordlist=rockyou.txt sshhash.txt
```

> **Think like an operator — the value chain.** John links the whole grimoire: the hash
> extracted from `/etc/shadow` (chapter 03), from the SAM database (chapter 04), the passphrase
> of a stolen SSH key (chapter 13). Each `*2john` turns a protected file into a hash you feed to
> the dictionary. It is the bridge between "I found an encrypted file" and "I have the password".

---

## 4. hashcat and rules — speed and intelligence

**hashcat** harnesses the **GPU**: billions of tries per second, far faster than John on CPU.
Its syntax rests on numeric **modes**.

```bash
hashcat -m 0 -a 0 hash.txt rockyou.txt         # -m 0 = MD5, -a 0 = dictionary attack
hashcat -m 1000 -a 0 ntlm.txt rockyou.txt      # -m 1000 = NTLM (Windows)
hashcat -m 1800 -a 0 shadow.txt rockyou.txt    # -m 1800 = SHA-512 crypt (/etc/shadow)
hashcat --show -m 1000 ntlm.txt                # show the results
```

**Rules** transform each dictionary word into dozens of variants:

```bash
hashcat -m 0 -a 0 hash.txt rockyou.txt -r /usr/share/hashcat/rules/best64.rule
# "password" → "Password", "password1", "p@ssw0rd", "PASSWORD!", "password2024"…
```

> **Think like an operator — rules beat dictionary size.** A user rarely turns `password` into
> something random: they make `Password1!`, `P@ssw0rd`. Rules encode exactly these human habits
> (initial capital, trailing digit, `a→@`, `o→0` substitutions). The **best64** or
> **OneRuleToRuleThemAll** set multiplies a modest wordlist by covering real mutations. The
> quality of the **rules** often matters more than the wordlist's size.

---

## 5. Hydra — online cracking of services

**Hydra** attacks **live** services by trying username/password pairs:

```bash
# SSH
hydra -l ablo -P rockyou.txt ssh://10.10.10.5
# FTP
hydra -l admin -P rockyou.txt ftp://10.10.10.5
# Web POST form (the trickiest: specify the field and the failure message)
hydra -l admin -P rockyou.txt 10.10.10.5 http-post-form \
  "/login:user=^USER^&pass=^PASS^:Invalid credentials"
```

| Option | Role |
|---|---|
| `-l` / `-L` | One username / a list of usernames |
| `-p` / `-P` | One password / a list (wordlist) |
| `-t` | Number of parallel tasks (caution: too many = denial of service) |
| `-f` | Stop at the first success |

> **Think like an operator — the online-cracking trade-off.** Hydra is **loud**: every attempt
> is a logged connection, and many services **lock** the account after N failures. So you limit
> the tries (a small targeted list, not all of rockyou), slow down (`-t 4`), and prefer
> **password spraying** — testing **one** very common password (`Summer2024!`) against **many**
> accounts, rather than many passwords against one account. Spraying slips under the lockout
> thresholds.

---

## 6. Disobey

- **You are told "this password is hashed, it can't be recovered".** You do not reverse it — you
  **guess** the input. Against a weak human password, the hash's one-way nature protects almost
  nothing.
- **You are told "this file is password-protected".** `ssh2john`, `zip2john`, `office2john` turn
  the protection into a simple hash to feed the dictionary. The "protection" is only strong if
  the password is.
- **You are told "the account locks after 3 failures".** You do not make 3 tries on one account:
  you make **1 try on 300 accounts** (spraying). Lockout counts failures per account, not
  passwords tested globally.
- **You are told "our policy requires 8 characters".** `Password1` is 9 characters and falls in
  a second. The required length says nothing about **unpredictability** — and rules target
  exactly the "compliant but obvious" passwords.

> **Principle.** Password cracking is the revenge of **human predictability** on mathematical
> strength. The hashing crypto is perfect; it is the passwords behind it that are weak, reused,
> derived from the date or the company name. The operator does not break SHA-256 — they exploit
> the fact that a human, ordered to create a secret, creates a guessable one. That is why the
> real defence is not "hashed" but **long, random, unique** (a password manager) and
> **two-factor authentication**.

---

## Key takeaways

1. **You crack, you do not decrypt**: hash candidates until they match.
2. **Offline** (John/hashcat, fast, invisible) vs **online** (Hydra, slow, loud).
3. **rockyou.txt** + **SecLists**: the starting wordlists.
4. **John** + the **`*2john`** converters (ssh2john, zip2john): crack any protected format.
5. **hashcat** (GPU) + **rules** (best64): speed and human mutations.
6. **`unshadow`** for `/etc/shadow`; **`-m 1000`** for NTLM.
7. **Hydra**: limit, slow down, prefer **password spraying** (1 password × N accounts).

---

## See also

- [[14-crypto-hashing]] — why you crack (one-way), recognising hashes
- [[03-linux-privilege-escalation]] — extracting a hash from `/etc/shadow`
- [[04-windows-fundamentals]] — extracting NTLM hashes (SAM, NTDS.dit)
- [[13-crypto-public-key]] — cracking an SSH key passphrase (`ssh2john`)
- [[20-web-enumeration]] — Hydra against web forms
- Room notes: [[../rooms/john-the-ripper]], [[../rooms/hydra]]
