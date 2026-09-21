---
title: "Security Principles (CIA, AAA, Defence in Depth)"
theme: "Principles"
level: "Foundational"
language: en
related_rooms:
  - "Security Principles"
  - "Careers in Cyber"
tags: [principles, cia, aaa, defence-in-depth, least-privilege, zero-trust, risk]
updated: 2026-09-20
---

# Security Principles (CIA, AAA, Defence in Depth)

> **In one sentence.** Beneath the tools and techniques of the previous twenty-nine chapters live a few
> **founding principles** that never change: what you protect (the CIA triad), how you control access
> (AAA), and how you organise defence (in depth, least privilege). Tools date; principles remain.
> Mastering them is understanding the *why* behind the whole grimoire.

**Guiding analogy.** Tools are the weapons; principles are the **military strategy**. You can know every
weapon without knowing how to win a battle. Principles say *what matters* (protect the right thing),
*where to place your forces* (layer the defences), and *who gets the keys* (the strict minimum). An
operator without principles is just a technician; with them, they think about security.

---

## 1. The CIA triad — what you protect

All security aims to preserve **three properties** of information. It is the absolute foundation:

| Property | Definition | Attack that violates it | Defence |
|---|---|---|---|
| **Confidentiality** | Only the authorised read | Data theft, eavesdropping (chapter 06) | Encryption, access control |
| **Integrity** | The data is not altered unnoticed | Tampering, injection (chapter 18) | Hashing, signatures (chapters 13-14) |
| **Availability** | The data is accessible when needed | Denial of service, ransomware | Redundancy, backups |

> **The click — every attack targets a property.** Take the whole grimoire with this grid: network
> eavesdropping (chapter 08) attacks **confidentiality**; SQL injection (chapter 18) that modifies data
> attacks **integrity**; ransomware that encrypts everything attacks **availability**. The CVSS score
> (chapter 27) actually measures the impact on these three axes. Knowing *which* property a threat
> targets is knowing which defence to oppose.

---

## 2. AAA / IAAA — controlling access

The access-management framework (already met in chapter 21):

| Letter | Concept | Question | Chapter |
|---|---|---|---|
| **Identification** | Who do you claim to be? | The username | 02, 16 |
| **Authentication** | Do you prove it? | Password, 2FA, key | 13, 15 |
| **Authorization** | What are you allowed to do? | The permissions | 01, 03 |
| **Accounting** | What did you do? | The logs | 25 |

> **The access chain, as strong as its weakest link.** Each letter is a family of flaws: enumerable
> identification (guessing accounts), weak authentication (chapter 15), broken authorization (chapter
> 16's IDOR), absent accounting (no logs = invisible intrusion, chapter 02). Bulletproof authentication
> is worthless if authorization lets things through, or if nothing is logged. Access security is that of
> its weakest link — the recurring theme of the whole grimoire.

---

## 3. Defence in depth — layering

**Principle:** never depend on **one** line of defence. You stack independent controls, so that one's
failure does not compromise the whole.

**The castle analogy.** You do not defend a castle with a single wall: moat, drawbridge, ramparts,
portcullis, keep, guard. Crossing one does not give you the place. In cybersecurity: firewall **and**
IDS **and** EDR **and** strong authentication **and** segmentation **and** backups.

> **Think like an operator — why the attacker loves the single layer.** The whole offensive grimoire
> exploits **single** defences: the perimeter firewall bypassed by an outbound reverse shell (chapter
> 10), signature-based antivirus evaded by obfuscation (chapter 28), the strong password bypassed by
> Pass-the-Hash (chapter 04). Each time, **one** supposedly sufficient defence falls. Defence in depth
> admits that **every** layer can give way — and ensures that is not enough. It is the structural
> antidote to the whole grimoire.

---

## 4. Least privilege — grant only what is needed

**Principle:** each user, process or service gets only the rights **strictly necessary** to its
function — no more.

> **Think like an operator — least privilege breaks the attack chains.** Almost all the grimoire's
> escalation comes from its **violation**: the web service running as root (chapter 03), the colleague
> added to the `docker` group (chapter 03), the cloud policy in `Action: *` (chapter 11), the
> over-permissive `sudo`. Every excess privilege is a rung the attacker climbs. Applying least privilege
> removes those rungs: even compromised, a limited account leads nowhere. It is the most cost-effective
> countermeasure there is.

---

## 5. The other structuring principles

| Principle | In one sentence |
|---|---|
| **Zero Trust** | "Never trust, always verify" — even inside the network |
| **Security by Design** | Build in security from the start, not as a final patch |
| **Fail secure** | On failure, lock down (deny) rather than open up |
| **Separation of duties** | No single person controls a critical process end to end |
| **Minimal attack surface** | Fewer exposed services = fewer doors (disable the unneeded) |
| **KISS / simplicity** | Complexity is security's enemy (more code = more flaws) |

> **Zero Trust against the "soft core".** The classic model — hard perimeter, trusted interior —
> collapses the moment an attacker gets in (chapter 10): they move freely inside (chapter 04's lateral
> movement). Zero Trust removes the notion of a "trusted interior": every request is authenticated and
> authorised, wherever it comes from. It is the structural answer to lateral movement.

---

## 6. Risk — security is a trade-off

**Absolute** security does not exist; you manage a **risk**. The formula that structures everything:

```
Risk = Threat × Vulnerability × Impact
```

You do not fix everything (impossible, too costly): you **prioritise** by risk. A critical flaw (CVSS
9.8, chapter 27) on an exposed server comes before a medium flaw on an isolated internal system. Four
strategies facing a risk: **reduce** it (fix), **transfer** it (insurance), **accept** it (if low), or
**avoid** it (remove the service).

> **Think like an operator — security costs, so does attacking.** The defender trades off: each control
> has a cost (money, friction, performance). The attacker trades off too: they look for the best
> effort/gain ratio, hence the weak link. Security is not armouring everything (impossible), but making
> the attack **more costly than the expected gain**. You do not aim for invulnerability — you aim not to
> be the easiest target.

---

## 7. Disobey (the principle of principles)

The whole grimoire was built on a single idea, which this chapter finally names:

- **You are told "it's secure".** Secure *against what*, *for which property* (C, I or D), *up to which
  link*? "Secure" without naming the threat is an empty word. The operator always asks: which security
  assumption, and where does it give way?
- **You are told "nobody would do that".** Security never rests on what a user *would normally* do, but
  on what an attacker *could* do. The "normal" is the designer's blind spot — and the operator's
  playground.
- **You are told "this layer protects us".** A single layer always gives way (defence in depth). The
  right question is not "does this defence hold?" but "what holds **when it gives way**?".
- **You are told "this account only has limited rights".** Verify it (least privilege violated
  everywhere, chapter 03). The real privilege almost always exceeds the advertised one.

> **The principle of principles.** Security is the art of identifying the **assumptions** — "this account
> is harmless", "this validation suffices", "nobody will get in" — and **testing** them one by one. Every
> chapter of this grimoire was just a variation of that move: find the badly-set assumption and reverse
> it. Tools will change, CVEs will age, but this reflex — **never accept trust without verifying it** —
> is the only principle that does not expire. That is what it means to think like a security operator.

---

## Key takeaways

1. **CIA**: Confidentiality, Integrity, Availability — the three properties every attack targets.
2. **AAA/IAAA**: Identification, Authentication, Authorization, Accounting — the access chain.
3. **Defence in depth**: layer up; every single defence eventually gives way.
4. **Least privilege**: grant only what is needed — breaks the escalation chains.
5. **Zero Trust**: never trust the inside — the answer to lateral movement.
6. **Risk = Threat × Vulnerability × Impact**: you prioritise, you do not eliminate everything.
7. The unifying principle: **identify the trust assumptions and test them** — the reflex that never
   expires.

---

## See also

- [[21-owasp-top-10]] — flaws as misplaced trust
- [[22-defensive-soc]] — defence in depth in practice
- [[03-linux-privilege-escalation]] — least privilege violated
- [[27-defensive-vulnerability-scanners]] — risk management and CVSS
- [[31-notable-exploits]] — when a single link gives way (EternalBlue, Log4Shell)
- Room notes: [[../rooms/security-principles]], [[../rooms/careers-in-cyber]]
