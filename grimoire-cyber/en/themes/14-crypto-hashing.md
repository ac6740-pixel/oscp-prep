---
title: "Cryptography — Hashing and Integrity"
theme: "Cryptography"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Hashing Basics"
tags: [crypto, hashing, hash, sha256, md5, salt, bcrypt, integrity, pass-the-hash]
updated: 2026-09-20
---

# Cryptography — Hashing and Integrity

> **In one sentence.** A hash turns any data into a fixed-size fingerprint, **one-way**: you
> cannot go back. It is how passwords are stored without being known, how a file is proven
> unaltered, and how malware is identified. Understanding hashing is understanding why you
> **crack** passwords instead of **decrypting** them.

**Guiding analogy.** Hashing is a **meat grinder**. You can turn a steak into mince, never the
reverse. Two identical steaks give the same mince (deterministic); changing a single gram gives
totally different mince (avalanche effect). And it is impossible, looking at the mince, to
reconstruct the steak. Hashing is that irreversible, reproducible operation.

---

## 1. What a hash function is

A **hash function** takes an input of any size and returns a fixed-size **fingerprint**.

```bash
echo -n "password" | sha256sum
# → 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
echo -n "password!" | sha256sum   # a single character changes…
# → …a TOTALLY different fingerprint (avalanche effect)
```

Four properties to know:

| Property | Meaning |
|---|---|
| **Deterministic** | The same input always gives the same fingerprint |
| **One-way** | From the fingerprint, you **cannot** recover the input |
| **Avalanche effect** | One bit changed → entirely different fingerprint |
| **Collision resistance** | Finding two inputs with the same fingerprint must be infeasible |

| Algorithm | Length (hex) | State |
|---|---|---|
| **MD5** | 32 | **Broken** (collisions) — quick identifier only |
| **SHA-1** | 40 | **Broken** (2017) — obsolete |
| **SHA-256** | 64 | Secure — current standard |
| **bcrypt / argon2** | variable | Designed **for** passwords (deliberately slow) |

---

## 2. Hashing ≠ encryption (the fundamental trap)

Recall from chapter 12, never to forget:

- **Encrypting** is reversible **with the key** (confidentiality).
- **Hashing** is **irreversible**, no key (fingerprint).

That is why you never "decrypt" a hashed password: there is nothing to decrypt. You **crack**
it — by hashing candidates until you get the same fingerprint (§5).

---

## 3. Password storage — the right and the wrong way

A site must **never** store passwords in cleartext. If hacked, every account falls (and users
reuse their passwords elsewhere). Best practice: store only the **hash**. At login, you hash
what the user types and compare against the fingerprints — without ever knowing the password.

But hashing is not enough. Two scourges:

**Rainbow tables.** An attacker precomputes the fingerprints of billions of common passwords. If
`password` → `5e8848…` always, they just search for `5e8848…` in their table to recover
`password`. Hashing alone does not protect weak passwords.

**The fix: salt.** You add to each password a **random and unique** value (the salt) before
hashing:

```
hash( "password" + "x7Qa9" ) → fingerprint1
hash( "password" + "k2Lm4" ) → fingerprint2   (same password, different fingerprint!)
```

> **Think like an operator — why salt changes everything.** Salt makes rainbow tables
> **useless**: you would need a table per salt. It also makes two users with the same password
> have **different** fingerprints (impossible to spot common passwords). A database dump without
> salt cracks en masse in minutes; the same **salted** dump forces you to attack each hash
> individually. It is the difference between a catastrophic leak and a manageable one.
> **bcrypt/argon2** further add **deliberate slowness**: each attempt is costly, which ruins
> brute force.

---

## 4. Recognising a hash

Before cracking, you must **identify** the algorithm — otherwise you launch the wrong tool.

| Clue | Likely algorithm |
|---|---|
| 32 hex characters | MD5 |
| 40 hex characters | SHA-1 |
| 64 hex characters | SHA-256 |
| Starts with `$2a$`, `$2b$` | bcrypt |
| Starts with `$6$` | SHA-512 crypt (Linux `/etc/shadow`) |
| Starts with `$1$` | MD5 crypt |
| `aad3b435...` (32 hex) | NTLM (Windows) |

```bash
hashid '5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8'
hash-identifier      # interactive tool
```

> **The prefix that speaks.** Linux `/etc/shadow` hashes carry their type between `$`:
> `$6$salt$fingerprint` = SHA-512. This format holds **the algorithm, the salt and the
> fingerprint** in one string — everything needed to launch cracking (chapter 15).

---

## 5. Hashing for integrity

Beyond passwords, hashing **proves a file has not changed**. You publish the expected
fingerprint; you recompute yours; if they match, the file is intact.

```bash
sha256sum image.iso                     # compute a downloaded file's fingerprint
# compare to the one published by the vendor → identical = authentic and intact file
```

> **Think like an operator — the fingerprint as IOC.** In malware analysis, a file's
> **SHA-256** is its universal identity: you paste it into **VirusTotal** or **MalwareBazaar**
> to instantly learn whether it is known, malicious, and since when (chapter
> [[28-malware-static-analysis]]). It is **the most shared IOC** between security teams.
> Conversely, an attacker changes one insignificant byte of their malware to change its hash and
> evade detections based on known fingerprints.

---

## 6. The Windows case — when the hash IS the password

Crucial recap from chapter 04: on Windows, for many authentication protocols, the **NTLM hash
directly serves to authenticate**. You do not need to crack it: you **replay** it
(*Pass-the-Hash*).

> **Think like an operator — the design flaw.** Normally, the hash's one-way nature protects:
> stealing the fingerprint does not give the password. But if the **system accepts the
> fingerprint itself** as proof of identity (the NTLM case), then stealing the hash **is
> enough** — the one-way nature protects nothing anymore. That is why extracting hashes from the
> SAM database or the `NTDS.dit` (chapter 04) is so devastating: no need to crack them to use
> them. The hash, meant to be an unusable fingerprint, becomes the key itself.

---

## 7. Disobey

- **You are told "the passwords are hashed, they're safe".** Not if the hash is **MD5/SHA-1
  without salt**: rainbow tables, mass cracking. "Hashed" says nothing about *how* — the
  algorithm and the salt decide everything.
- **You are told "you can't reverse a hash".** True — but you do not need to reverse it: you
  **guess** the input and hash until it matches (chapter 15). One-way does not prevent brute
  force on weak passwords.
- **You are told "stealing the fingerprint is useless".** On Windows (NTLM), the fingerprint
  *is* the key (Pass-the-Hash). The "one-way" property protects only if the system requires the
  password, not its hash.
- **You are told "this file is legitimate, its hash proves it".** A hash proves **integrity**
  (not modified), not **benignity**: malware has a perfectly valid hash too. Intact ≠ harmless.

> **Principle.** A hash is a **one-way** guarantee whose strength depends entirely on context:
> the chosen algorithm, the presence of a salt, the slowness, and above all **what the system
> does with the fingerprint**. The operator does not break the hash function — they exploit the
> weak passwords behind it, the missing salt, or a system that confuses the fingerprint with the
> key.

---

## Key takeaways

1. **Hashing is one-way**: you **crack**, you do not decrypt.
2. **MD5/SHA-1 broken**, **SHA-256 secure**, **bcrypt/argon2** made for passwords.
3. **Salt = unique random value**: ruins rainbow tables, masks common passwords.
4. **Recognise first** (`hashid`): the `$6$`, `$2b$` prefix, the length.
5. **A file's SHA-256** = universal IOC (VirusTotal, MalwareBazaar).
6. **Windows NTLM**: the hash *is* the key → Pass-the-Hash, no cracking needed.
7. A hash proves **integrity**, never **innocence**.

---

## See also

- [[15-crypto-password-cracking]] — concretely cracking these hashes (John, hashcat)
- [[12-crypto-basics]] — encode ≠ encrypt ≠ hash
- [[04-windows-fundamentals]] — SAM, NTDS.dit, Pass-the-Hash
- [[03-linux-privilege-escalation]] — extracting and cracking an `/etc/shadow` hash
- [[28-malware-static-analysis]] — the hash as a binary's identity
- Room note: [[../rooms/hashing-basics]]
