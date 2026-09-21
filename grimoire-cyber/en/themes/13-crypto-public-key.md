---
title: "Cryptography — Public Key, Signatures and PGP"
theme: "Cryptography"
level: "Intermediate"
language: en
related_rooms:
  - "Public Key Cryptography Basics"
tags: [crypto, rsa, diffie-hellman, asymmetric, signature, certificate, pgp, gpg, ssh]
updated: 2026-09-20
---

# Cryptography — Public Key, Signatures and PGP

> **In one sentence.** Public-key (asymmetric) cryptography solves two problems symmetric
> cannot: **exchanging a secret without meeting** and **proving an identity**. It is what makes
> HTTPS, SSH, certificates, code signing and encrypted mail possible — all digital trust rests
> on it.

**Guiding analogy.** Take the padlock from chapter 12. The public key is the **open padlock**
handed to all; the private key is the **only key** that opens it. Two opposite uses follow: if
**you encrypt** with your public key, only you read (confidentiality); if **you encrypt** with
your private key, everyone verifies it came from you (signature). The same key pair serves
secrecy **and** proof — depending on which direction you use it.

---

## 1. The directional principle

One key pair, two directions, two guarantees:

| You use… | Result | Guarantee |
|---|---|---|
| The recipient's **public** key to encrypt | Only they decrypt (private key) | **Confidentiality** |
| Your **own** private key to sign | Everyone verifies with the public key | **Authenticity + integrity** |

> **The click to have.** Confidentiality and signature are the **same mechanism travelled in
> reverse**. Encrypt *for* someone = their public key. Sign *as* yourself = your private key.
> Remembering this symmetry avoids all confusion for the rest of applied cryptography.

---

## 2. RSA — the historic pillar

**RSA** (Rivest-Shamir-Adleman, 1977) is the best-known asymmetric algorithm. Its security
rests on a mathematical fact from chapter 12: **multiplying two large primes is easy, recovering
those factors is near-impossible**.

```
Pick two large primes p and q (secret).
n = p × q  is public (easy to compute).
Recovering p and q from n alone = infeasible for large numbers.
→ n is part of the public key; p and q are at the core of the private key.
```

> **Think like an operator — when RSA falls.** You do not break a properly implemented RSA.
> But you win when:
> - **The key is too short** (512, 1024 bits): factorable with enough power.
> - **The primes are poorly chosen** (too close, reused across keys): tools like
>   **RsaCtfTool** exploit dozens of these weaknesses.
> - **The private key leaks** (a poorly protected `id_rsa`, a Git repo): nothing left to
>   break.
>
> In CTFs as in the real world, RSA breaks through its **parameters**, not its maths.

---

## 3. Diffie-Hellman — agreeing on a secret in public

**Diffie-Hellman (DH)** solves an apparent miracle: two people establish a **shared secret key**
by exchanging messages **over a public channel**, without ever transmitting the key itself.

**The paint analogy.** Alice and Bob want a shared secret colour. They publicly agree on a base
colour (yellow). Each mixes in **their** secret colour and exchanges the mix (in plain view).
Then each adds **their** secret colour to the received mix. Result: both get the **same** final
colour — which a spy, seeing the public mixes, cannot reconstruct, because "un-mixing" paint is
impossible.

> **DH's role.** It is exactly the key exchange at the heart of TLS and SSH: establishing the
> **symmetric session key** (chapter 12) without ever exposing it. DH also provides *forward
> secrecy*: even if the private key leaks later, past sessions stay protected.

---

## 4. Digital signatures and certificates

A **digital signature** proves **who** wrote a message and that it was **not modified**:

```
1. Hash the message (fingerprint — chapter 14).
2. Encrypt that fingerprint with THEIR PRIVATE key → that is the signature.
3. The recipient decrypts the signature with the sender's PUBLIC key,
   recomputes the fingerprint of the received message, and compares.
   → Identical = authentic and intact. Different = forged or spoofed.
```

A **certificate** is a public key **plus** an identity, all **signed by a trusted authority**
(CA). It is what an HTTPS server presents ([[07-networking-secure-protocols]]) to prove "I
really am your-bank.com". The chain of trust climbs up to root CAs your system takes on faith.

> **Think like an operator — attack the trust, not the signature.** You do not forge an RSA
> signature. You attack the **chain of trust**: a **self-signed** certificate accepted by a
> user who clicks "continue"; a **compromised CA** signing fake certificates; a malicious
> binary **signed with a stolen certificate** to look legitimate (an advanced-group technique).
> The signature is strong; it is the *trust granted* that is manipulated.

---

## 5. SSH and keys — the crypto you use every day

SSH ([[02-linux-users-processes]], [[07-networking-secure-protocols]]) illustrates this whole
chapter. Key authentication replaces the password:

```bash
ssh-keygen -t ed25519          # generate a pair (private id_ed25519 + public .pub)
# The PUBLIC key goes into ~/.ssh/authorized_keys on the server.
# The PRIVATE key stays with you, protected by chmod 600 (and ideally a passphrase).
ssh -i id_ed25519 ablo@target  # authenticate with the private key
```

The server challenges the client to prove it holds the **private** key matching an authorised
**public** key — without ever transmitting the private one. Pure asymmetric.

> **Think like an operator.** A stolen SSH private key (`id_rsa`) = passwordless, reusable
> access. You hunt them everywhere after access: `~/.ssh/`, backups, Git repos, `history`. A
> **passphrase-protected** key forces you to crack that passphrase (`ssh2john` + John, see
> [[15-crypto-password-cracking]]). And placing **your** public key into an `authorized_keys` =
> persistence (chapter 02).

---

## 6. PGP / GPG — encrypting and signing files and mail

**PGP** (*Pretty Good Privacy*) and its free implementation **GPG** apply asymmetric crypto to
mail and files: encrypt *for* a recipient, sign *as* yourself.

```bash
gpg --gen-key                          # generate your key pair
gpg --encrypt --recipient bob file     # encrypt FOR bob (his public key)
gpg --decrypt file.gpg                 # decrypt with YOUR private key
gpg --sign file                        # sign with YOUR private key
gpg --verify file.sig                  # verify a signature
```

> **Think like an operator.** In CTF/forensics, you meet GPG-encrypted files or messages: the
> question becomes "where is the **private key**, and is it protected by a crackable
> passphrase?". The GPG's security then reduces to protecting the private key — again chapter
> 12's principle: the crypto is strong, you attack the mislaid key.

---

## 7. Disobey

- **You are told "this certificate guarantees the site's identity".** It guarantees it *if* the
  chain of trust holds. A self-signed accepted, a failing CA, a stolen certificate: the identity
  is proven only up to the weakest trust link.
- **You are told "RSA 2048 is unbreakable".** The algorithm, yes. But poorly generated primes,
  a reused key, weak padding, a leaked private key: you win without ever factoring. You attack
  the implementation.
- **You are told "the private key never leaves the machine".** Except it lives in a file, often
  poorly protected (over-open `chmod`), sometimes in a backup or a repo. "Never leaves" is an
  intention, not a verified fact.
- **You are told "this binary is signed, so it's safe".** Signed ≠ benign: a stolen signature or
  a lax CA makes malware "trusted". A signature proves origin, not innocence.

> **Principle.** Asymmetric crypto builds all digital trust on one assumption: *the private key
> stays private, and the signing authority is honest*. The operator does not attack the maths —
> they attack these two assumptions: the leaked key, the failed authority, the user who clicked
> "continue". Trust is a link, and every link is tested.

---

## Key takeaways

1. **One pair, two directions**: encrypt with the **public** key (secrecy); sign with the
   **private** key (proof).
2. **RSA** rests on the difficulty of factoring; it falls through its **parameters**, not its
   maths.
3. **Diffie-Hellman**: establish a shared key over a public channel (the heart of TLS/SSH).
4. **Signature** = fingerprint encrypted with the private key; **certificate** = public key +
   identity signed by a CA.
5. **You attack the chain of trust**, not the signature: self-signed, compromised CA, stolen
   certificate.
6. **Stolen SSH private key** = passwordless access; **passphrase key** = to be cracked.
7. **PGP/GPG**: security reduces to protecting the private key.

---

## See also

- [[12-crypto-basics]] — symmetric vs asymmetric, modulo, the foundation
- [[14-crypto-hashing]] — the fingerprint at the heart of signatures
- [[15-crypto-password-cracking]] — cracking a key passphrase (`ssh2john`)
- [[07-networking-secure-protocols]] — TLS, certificates, SSH in real use
- Room note: [[../rooms/public-key-cryptography-basics]]
