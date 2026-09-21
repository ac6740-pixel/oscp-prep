---
title: "Networking — Secure Protocols (TLS, SSH, VPN)"
theme: "Networking"
level: "Intermediate"
language: en
related_rooms:
  - "Networking Secure Protocols"
tags: [networking, tls, https, ssh, sftp, vpn, encryption, certificates, mitm]
updated: 2026-09-20
---

# Networking — Secure Protocols (TLS, SSH, VPN)

> **In one sentence.** The founding protocols speak in cleartext (chapter 06). Security was
> **bolted on top**: the same protocol, plus a layer of encryption, gives its secure
> version. Understanding *what* that layer protects — and *what it does not* — separates the
> operator who knows where to strike from the one who breaks their teeth on ciphertext.

**Guiding analogy.** A cleartext protocol is a postcard: the postman, the neighbour, anyone
who handles it can read it. Encryption is the **sealed envelope**: the content becomes
unreadable in transit. But the envelope hides neither the **address** (you see who you write
to), nor the **fact** that you write, nor what happens **before** sealing it and **after**
opening it. The operator attacks the edges of the envelope.

---

## 1. The principle: the "S" for secure

Most secure protocols are simply their cleartext version **wrapped in TLS** (see §2):

| Cleartext | Port | Secure | Port | What changes |
|---|---|---|---|---|
| HTTP | 80 | **HTTPS** | 443 | Encrypted web |
| FTP | 21 | **FTPS** | 990 | Encrypted file transfer |
| SMTP | 25 | **SMTPS** | 465 | Encrypted mail sending |
| POP3 | 110 | **POP3S** | 995 | Encrypted mail receiving |
| IMAP | 143 | **IMAPS** | 993 | Encrypted mail sync |
| Telnet | 23 | **SSH** | 22 | Encrypted remote shell (a redesign, not just TLS) |

> **The mnemonic.** Many secure ports are "the cleartext port + an offset" or a nearby value
> to memorise (443, 993, 995, 465, 990). A scan showing 993/995 instead of 110/143 says
> "this admin encrypted their mail". A scan still showing **110/143/21/23 open** is an
> invitation to sniff.

---

## 2. TLS — the universal seal

**TLS** (*Transport Layer Security*, SSL's successor) is the layer that encrypts most of the
Internet's secure traffic. It provides three guarantees:

1. **Confidentiality** — the content is encrypted, unreadable in transit.
2. **Integrity** — any tampering is detected.
3. **Authentication** — the **certificate** proves the server's identity.

**The TLS handshake** (simplified):

```
Client                                Server
  │──────── ClientHello ────────────▶│  "here are the algorithms I support"
  │◀─── ServerHello + Certificate ────│  "let's pick this one, here's my identity"
  │   [verifies the certificate with   │
  │    a trusted authority]            │
  │──── key exchange (asymmetric) ────▶│  a shared session key is established
  │◀════ encrypted traffic (symmetric)═▶│  the rest is fast and encrypted
```

> **Why asymmetric THEN symmetric?** Asymmetric encryption (public key) is secure but slow;
> it is used only to **secretly exchange a session key**. After that, all traffic uses fast
> symmetric encryption. The best of both worlds — detailed in [[12-crypto-basics]] and
> [[13-crypto-public-key]].

**The certificate** is issued by a **certificate authority** (CA) your browser deems
trustworthy. It is what stops an impostor from impersonating your bank — in theory.

> **Think like an operator — attacking TLS at the edges.** You do not break AES. You attack
> around it:
> - **Interception with a forged certificate.** As Man-in-the-Middle, you present the victim
>   *your* certificate. If it is not signed by a trusted CA, the browser warns — but the user
>   **often clicks "continue anyway"**. The flaw is not TLS, it is the human who ignores the
>   warning.
> - **SSL stripping.** You force the victim to stay on HTTP (cleartext) instead of switching
>   to HTTPS, by sitting between them and the server. Countered by **HSTS** (see
>   [[16-web-fundamentals]]).
> - **Old versions / weak suites.** SSLv3, TLS 1.0, RC4: obsolete configs a scan
>   (`sslscan`, `testssl.sh`) reveals and you exploit.
> - **The metadata stays in cleartext.** The **SNI** (the requested site name) and the
>   server's certificate are visible: you know *which* site the victim connects to, even
>   without reading the content.

---

## 3. SSH — the encrypted shell (the swiss army knife)

**SSH** (*Secure Shell*, port 22) replaces Telnet: a remote shell, but **encrypted and
authenticated**. It is the most important administration protocol on Linux, and an offensive
tool in its own right.

Seen in detail on the key side in [[02-linux-users-processes]] and
[[13-crypto-public-key]]. Here, its network superpowers:

```bash
ssh ablo@target                         # encrypted remote shell
scp file ablo@target:/tmp/              # encrypted file copy
sftp ablo@target                        # interactive transfer (replaces FTP)

# --- Pivoting: SSH's real offensive power ---
ssh -L 8080:127.0.0.1:80 ablo@target    # LOCAL port forwarding:
#   port 8080 of MY machine → the target's internal port 80
ssh -D 9050 ablo@target                 # dynamic SOCKS proxy:
#   all my traffic exits THROUGH the target (pivot into its internal network)
ssh -R 4444:127.0.0.1:22 attacker@me    # REVERSE port forwarding:
#   expose an internal service to the outside
```

> **Think like an operator — SSH as a pivot.** SSH is not just a shell: it is a **tunnel**.
> Once you have access to a machine straddling two networks, port forwarding (`-L`) and the
> dynamic proxy (`-D`) let you reach **internal** services normally unreachable (those
> `127.0.0.1`-bound services from chapter 02). It is encrypted lateral movement, through a
> perfectly legitimate channel the firewall loves. `-R` (reverse) even lets you get back out
> of a segmented network.

> **SFTP and FTPS, not to be confused.** **SFTP** is a subsystem of **SSH** (nothing to do
> with FTP, despite the name) — simple, on port 22. **FTPS** is the old **FTP + TLS** —
> heavier (multiple ports, disliked by firewalls). In practice, prefer SFTP.

---

## 4. VPN — the private tunnel

A **VPN** (*Virtual Private Network*) creates an **encrypted tunnel** between your machine
and a remote network: you become, virtually, a member of that network, as if physically
plugged into it.

**Analogy.** The VPN is a private pneumatic tube dug through the public Internet: nobody sees
what flows through it, and you emerge directly inside the remote network, behind its
firewall.

Two uses, opposite:

| Use | Who | Goal |
|---|---|---|
| **Remote-access VPN** | An employee, a pentester | Join the company's internal network from outside |
| **Privacy VPN** | An individual | Hide their IP and encrypt their traffic (e.g. TryHackMe provides a VPN to reach the labs) |

> **Think like an operator — the two faces of the VPN.**
> - **In recon/attack**, the VPN is your way in: many labs and enterprise networks are only
>   reachable through it. Compromising an employee's VPN account means landing **directly
>   inside** the network, short-circuiting all perimeter defences.
> - **For anonymity**, the VPN shifts the trust: your ISP no longer sees anything, but the
>   **VPN provider sees everything**. "Hiding your traffic" with a VPN is handing it to
>   someone else. A clear-eyed operator knows a VPN potentially logs as much as an ISP.

---

## 5. What encryption does NOT protect

The most important point of the chapter. Encryption seals the **content in transit**. It
leaves exposed:

| Still visible / vulnerable | Why |
|---|---|
| **Metadata** | Source/destination IP, size, timing, SNI, certificate |
| **The endpoints** | Before encryption (your machine) and after decryption (the server) — that is where you attack |
| **The human** | Who clicks "continue" on a certificate warning |
| **The configuration** | Old versions, weak suites, expired/self-signed certificates |
| **Downgrade** | Forcing a return to cleartext (SSL stripping) if HSTS is absent |

> **The fundamental principle.** "It's encrypted, so it's safe" is a **beginner's mistake**.
> Encryption protects data *on the wire*, between two points. The operator does not fight the
> wire — they attack the **endpoints** (a keylogger on the host, a compromised server), the
> **metadata** (who talks to whom, when), the **configuration** (the cryptographic weak link)
> and the **human** (the ignored warning). You do not break the envelope: you read over the
> shoulder of whoever opens it.

---

## 6. Disobey

- **You are told "this site is secure, there's the padlock".** The padlock only proves the
  connection is encrypted, **not** that the site is honest: a phishing site over HTTPS also
  has its padlock. The padlock reassures; it should not.
- **You are told "the traffic is encrypted, no point capturing it".** False: the metadata
  (to whom, when, how much) already says a lot; and a misconfigured TLS or a wrongly accepted
  certificate opens the content. You always capture — you sort afterwards.
- **You are told "the VPN makes you anonymous".** It shifts the trust to the provider, it
  does not remove it. "Anonymous" means "visible to someone else".
- **You are told "this port only exposes an encrypted service, nothing to do".** The service
  is still attackable *above* the encryption (weak authentication, brute force on SSH/RDP,
  application vulnerability). Encrypted does not mean invulnerable.

> **Principle.** Encryption turns an eavesdropping problem into a problem of **endpoints,
> metadata and configuration**. The competent operator does not waste time attacking the
> mathematics; they attack everything around it. Look for the flaw where the encryption ends
> — that is almost always where it is.

---

## Key takeaways

1. **Secure = cleartext + encryption layer**: HTTPS=HTTP+TLS, POP3S=POP3+TLS…
2. **Secure ports**: 443, 993, 995, 465, 990; SSH=22.
3. **TLS**: asymmetric to exchange the key, symmetric for the traffic (fast).
4. **You do not attack AES**: you attack the endpoints, the metadata, the config, the human.
5. **SSH is a tunnel**: `-L`, `-D`, `-R` = encrypted pivoting and lateral movement.
6. **The VPN shifts trust**; compromising VPN access = getting behind the firewall.
7. **The padlock ≠ honest site.** Encrypted ≠ safe.

---

## See also

- [[06-networking-models-protocols]] — the cleartext versions and the ports
- [[12-crypto-basics]] — symmetric vs asymmetric, the foundation of TLS
- [[13-crypto-public-key]] — certificates, PKI, SSH keys
- [[08-networking-traffic-analysis]] — capturing, and seeing what encryption leaks
- [[16-web-fundamentals]] — HTTPS, HSTS, security headers
- Room note: [[../rooms/networking-secure-protocols]]
