---
title: "Cryptography — The Basics"
theme: "Cryptography"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Cryptography Basics"
tags: [crypto, encryption, symmetric, asymmetric, xor, caesar, key, modulo]
updated: 2026-09-20
---

# Cryptography — The Basics

> **In one sentence.** Cryptography makes a message unreadable to everyone except whoever
> holds the key. It is the foundation of HTTPS, SSH, VPNs, stored passwords — in short, of all
> modern security. An operator need not be a mathematician, but must know **what each tool
> protects, and where the implementation betrays the theory**.

**Guiding analogy.** Encryption is a safe. The **algorithm** is the safe's brand (known to
all, vetted by experts); the **key** is the combination (secret). Security **never** rests on
the brand being secret — a good safe stays secure even if everyone knows its model. It rests
only on the combination staying secret. That is Kerckhoffs's principle, and the opposite — the
"secret homemade cipher" — is the amateur's first reflex and first mistake.

---

## 1. The founding vocabulary

| Term | Definition |
|---|---|
| **Plaintext** | The original readable message |
| **Ciphertext** | The message made unreadable |
| **Encryption** | Plaintext → ciphertext |
| **Decryption** | Ciphertext → plaintext (with the key) |
| **Key** | The secret that governs encryption/decryption |
| **Cipher** (algorithm) | The mathematical method used (AES, RSA…) |

> **Kerckhoffs's principle, to engrave.** *A system must stay secure even if everything but
> the key is public.* Strength comes from the **key**, not from the algorithm being secret.
> Serious algorithms (AES, RSA) are **public**, audited by the whole world for decades. A
> "secret homemade" algorithm has not been tested — so it is weak. That is why the operator
> distrusts any "proprietary crypto".

---

## 2. Historical ciphers — to grasp the idea

Weak today, but they teach the mechanisms.

**Caesar** — shift each letter by a fixed amount (the key):

```
Plain:  HELLO      shift of 3 →
Cipher: KHOOR
```

Cracked in seconds: only 25 possible keys (brute force), or letter-frequency analysis.
**ROT13** is a Caesar of 13.

> **Think like an operator — recognise and crack.** Faced with a simple ciphertext: if word
> lengths are preserved and there is a single shift, it is a substitution cipher (Caesar,
> Vigenère). **CyberChef** (see [[29-malware-cyberchef]]) and its "Magic" detect and crack
> these classics automatically. Many CTFs and amateur malware still rely on them.

---

## 3. XOR — the king operation

**Exclusive OR** (XOR, written ⊕) is the simplest and most widespread encryption operation in
practice — a building block of many modern algorithms and countless malware.

```
0 ⊕ 0 = 0     1 ⊕ 0 = 1
0 ⊕ 1 = 1     1 ⊕ 1 = 0
```

Its **magic property**: applying XOR twice with the same key **gives back the original**.

```
"HELLO" ⊕ key = cipher
cipher  ⊕ key = "HELLO"
```

A **single** algorithm encrypts *and* decrypts. Three lines of code, very fast.

> **Think like an operator — XOR in malware.** Its simplicity makes it malware authors'
> favourite for **masking** strings (C2 URLs, commands) and fooling signature-based
> antivirus. A single-byte-key XOR is cracked by brute force (256 keys):
>
> ```bash
> python3 -c "d=open('f.bin','rb').read(); [print(k, bytes(b^k for b in d[:20])) for k in range(256)]"
> ```
>
> If the key repeats (repeating XOR), statistical analysis recovers it. It is a pillar of
> malware analysis ([[28-malware-static-analysis]]).

---

## 4. Symmetric vs asymmetric — THE distinction

All modern cryptography splits into two families:

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | **One** shared key | **A pair**: public + private |
| Encrypts with | The secret key | The **public** key |
| Decrypts with | The **same** secret key | The private key |
| Speed | **Fast** | **Slow** |
| Examples | AES, ChaCha20, DES | RSA, ECC, Diffie-Hellman |
| Problem | How to **share** the key without it leaking? | Solves this problem |

**The key distribution problem.** Symmetric is fast but assumes both parties **already share**
the secret key — how do you transmit it without a spy intercepting it? Asymmetric elegantly
solves this paradox: you encrypt with someone's **public** key (which they can broadcast to the
world), and only they decrypt with their **private** key.

**The padlock analogy.** The public key is an **open padlock** I hand to everyone. Anyone can
close a box with it (encrypt), but only I hold the **key** that opens it (decrypt). Handing out
open padlocks compromises nothing.

> **The best of both worlds (this is TLS and SSH).** Asymmetric is too slow for large volumes.
> The universal solution: use **asymmetric** just to secretly exchange a **symmetric session
> key**, then encrypt all traffic with **symmetric** (fast). This is exactly the TLS handshake
> ([[07-networking-secure-protocols]]) and how SSH works. Understanding this marriage is
> understanding the Internet's encryption.

---

## 5. A little mathematics: the modulo

Asymmetric rests on **modular arithmetic** — "clock arithmetic". `17 mod 12 = 5` (17 o'clock =
5 on a dial). Its cryptographic virtue: it is an operation **easy one way, very hard to
reverse**. Multiplying two large primes is trivial; recovering those two factors from the
product is near-impossible (for large numbers). This "easy/hard" asymmetry is the foundation of
RSA ([[13-crypto-public-key]]).

---

## 6. Disobey

- **You are told "I invented my own encryption, it's unbreakable".** That is a confession of
  weakness: unaudited = unreliable. Homemade crypto is almost always broken. Robustness comes
  from public exposure, not from the method being secret.
- **You are told "it's encrypted, so unreadable".** Maybe in transit — but the key may lie in
  the code, the config, memory; the algorithm may be obsolete (DES, RC4); the XOR may have a
  single-byte key. You do not attack the maths, you attack their **implementation**
  ([[07-networking-secure-protocols]]).
- **You are told "this text is encoded, it's protected".** **Encoding is not encryption**:
  Base64, hex, URL-encoding are reversible **without a key** (see §7). Confusing the two is a
  flaw in itself — many "protections" are just disguised encoding.

> **Principle.** Well-designed cryptography is strong; it is almost always its **environment**
> that gives way: a mislaid key, an outdated algorithm, encoding taken for encryption, homemade
> crypto never tested. The operator does not fight AES — they look for the key under the
> doormat.

---

## 7. A trap never to confuse: encode ≠ encrypt ≠ hash

| Operation | Purpose | Reversible? | Key? |
|---|---|---|---|
| **Encode** (Base64, hex) | Represent data in another format | **Yes, trivially** | No |
| **Encrypt** (AES, RSA) | Make secret | Yes, **with the key** | Yes |
| **Hash** (SHA-256) | One-way fingerprint | **No** | No |

> **Base64** (`SGVsbG8=`) looks like ciphertext to a beginner, but decodes with no key at all:
> `echo "SGVsbG8=" | base64 -d`. Seeing these three notions as distinct is a fundamental
> reflex — developed on the hashing side in [[14-crypto-hashing]].

---

## Key takeaways

1. **Kerckhoffs**: security comes from the **key**, never from the algorithm being secret.
2. **XOR**: encrypts and decrypts with the same key; malware's favourite; crackable if the key
   is short.
3. **Symmetric** (one key, fast, AES) vs **asymmetric** (key pair, slow, RSA).
4. **The key distribution problem**: asymmetric solves it (open padlock).
5. **TLS/SSH** = asymmetric to exchange the key, symmetric for the traffic.
6. **Encode ≠ encrypt ≠ hash**: Base64 decodes without a key.
7. You attack the **implementation**, not the mathematics.

---

## See also

- [[13-crypto-public-key]] — RSA, Diffie-Hellman, certificates, PGP
- [[14-crypto-hashing]] — the one-way, password storage
- [[07-networking-secure-protocols]] — TLS/SSH: crypto in action
- [[29-malware-cyberchef]] — decoding and cracking classic ciphers
- Room note: [[../rooms/cryptography-basics]]
