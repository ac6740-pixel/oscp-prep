---
title: "Web — OWASP Top 10"
theme: "Web & Offensive"
level: "Intermediate"
language: en
related_rooms:
  - "OWASP Top 10 2025: IAAA Failures"
  - "OWASP Top 10 2025: Application Design Flaws"
  - "OWASP Top 10 2025: Insecure Data Handling"
tags: [web, owasp, injection, ssrf, access-control, misconfiguration, iaaa]
updated: 2026-09-20
---

# Web — OWASP Top 10

> **In one sentence.** The **OWASP Top 10** is the reference list of the ten most critical web flaw
> categories, built by the community from real-world data. It is not a list of exploits, but a
> **map of weaknesses**: where the operator looks, and where the defender must protect first. It is
> the thread that ties the whole web theme together.

**Guiding analogy.** The OWASP Top 10 is the **annual report of the ten most frequent burglary
causes**: unlocked door, window left open, key under the doormat… It does not say how to burgle a
specific house, but where to look first — because these ten weaknesses recur everywhere. The
operator knows it by heart; the defender makes it their checklist.

---

## 1. What the OWASP Top 10 is

**OWASP** (*Open Worldwide Application Security Project*) is a non-profit that publishes, every few
years, the **Top 10** web application security risks. Each category groups a family of flaws,
ranked by real prevalence and impact.

> **Why it structures the whole web theme.** Chapters 16 to 20 were the **tools and mechanisms**;
> the OWASP Top 10 is the **reading grid** that organises them. SQL injection (chapter 18), XSS
> (chapter 17), SSRF to cloud metadata (chapter 11): each is an entry in the Top 10. Knowing it
> gives you a systematic **audit method** rather than searching at random.

---

## 2. The ten categories

Here are the main categories (the exact title and order shift between editions; the ideas stay
stable):

| # | Category | In one sentence | Seen in chapter |
|---|---|---|---|
| **A01** | **Broken Access Control** | You access what should be forbidden | 16 (IDOR) |
| **A02** | **Cryptographic Failures** | Sensitive data poorly (or not) encrypted | 12-14 |
| **A03** | **Injection** | Input interpreted as code (SQLi, XSS, commands) | 17, 18 |
| **A04** | **Insecure Design** | The flaw is in the logic, not the code | — |
| **A05** | **Security Misconfiguration** | Default settings, verbosity, exposed services | 04, 11 |
| **A06** | **Vulnerable Components / Supply Chain** | An obsolete or tampered third-party library | 09 (versions) |
| **A07** | **Authentication Failures** | Weak passwords, poorly managed sessions | 15, 16 |
| **A08** | **Data/Software Integrity Failures** | Unverified updates or data | 13 (signatures) |
| **A09** | **Logging & Alerting Failures** | You record nothing, you detect nothing | 02, 25 |
| **A10** | **SSRF** | You force the server to request on your behalf | 11 |

---

## 3. A01 — Broken Access Control (the #1)

The most widespread flaw: **accessing resources or actions that should be forbidden**.

- **IDOR** (*Insecure Direct Object Reference*): `?id=42` → `?id=43` gives access to another user's
  invoice. The server does not verify that **this** user is allowed to see **this** object.
- **Elevation**: a plain user reaches `/admin` for lack of a server-side check.
- **Method/field forcing**: `role=user` changed to `role=admin` (chapter 16).

> **Think like an operator.** Access control is often implemented **at the interface** (the button
> is not shown, the link is not displayed) but **not at the server**. So you access the URL or the
> API directly: the server, failing to re-verify, serves the resource. It is chapter 16's "disobey"
> elevated to the world's #1 flaw.

---

## 4. A03 — Injection, and the unifying principle

Injection (SQL in chapter 18, XSS in chapter 17, command injection, LDAP…) shares **one single
cause**: a user input is **interpreted as code** instead of staying data.

> **The cross-cutting principle.** Whether it is `' OR '1'='1` in a SQL query, `<script>` in a page,
> or `; rm -rf /` in a field passed to a shell, it is **always** the same flaw: mixing code and
> data. The fix is also always the same family: **separate the two** (prepared statements, output
> escaping, allowlists). Understand injection once, and you recognise it everywhere.

---

## 5. A05 — Misconfiguration, A06 — Vulnerable Components

Two categories that punish negligence rather than a code defect:

- **A05 — Misconfiguration**: default credentials (`admin/admin`), exposed debug pages, verbose
  error messages (revealing the stack, the versions), public buckets (chapter 11), missing security
  headers (chapter 16), listable directories.
- **A06 — Vulnerable Components**: an obsolete third-party library (an old jQuery, an unpatched
  framework) carries known CVEs. This is what version detection reveals (chapter 09): `whatweb`, the
  version in the headers.

> **Think like an operator.** These two categories are the most cost-effective hunting ground: no
> sophisticated exploit needed, just spotting the box left on "default" or the version left
> "obsolete". **Log4Shell** (chapter 31) is the archetype of A06: a ubiquitous logging library, one
> flaw, millions of systems hit at once.

---

## 6. A10 — SSRF, and the cloud link

**SSRF** (*Server-Side Request Forgery*): you force the server to make a request **on its side**,
toward an address you choose.

```
?url=http://internal/admin          → reach an internal service
?url=http://169.254.169.254/...     → steal cloud credentials (chapter 11!)
?url=file:///etc/passwd             → read a local file
```

> **Think like an operator.** SSRF illustrates chapter 11's "disobey" principle: a server that
> trusts a user-supplied URL becomes a **proxy** to everything it can reach — the internal network,
> local files, and above all the **cloud metadata service** (`169.254.169.254`) that hands over the
> IAM keys. An SSRF on a cloud app = takeover of the resources. That is why it joined the Top 10.

---

## 7. IAAA — the identity framework (A01 + A07 + A09)

The "IAAA Failures" room groups the failures around **IAAA**, the access-management framework:

| Letter | Concept | Question |
|---|---|---|
| **Identification** | Who do you claim to be? | The username |
| **Authentication** | Do you prove it? | The password, the 2FA |
| **Authorization** | What are you allowed to do? | The permissions |
| **Accounting** | What did you do? | The logs (chapter 25) |

> **Think like an operator.** Each IAAA link is a family of flaws: enumerable identification
> (guessing usernames), weak authentication (crackable passwords, chapter 15; no 2FA), broken
> authorization (A01, IDOR), and absent accounting (A09: if nothing is logged, the intrusion is
> invisible — the attacker's dream, chapter 02). A security chain never stronger than its weakest
> link.

---

## 8. Disobey

- **You are told "you only have access to your own data".** Change the identifier in the URL
  (`?id=42`→`43`). If the server does not re-verify ownership (IDOR, A01), it serves you someone
  else's data. The restriction existed only at display.
- **You are told "this configuration is the default, so it's standard".** "Default" = known to all,
  hence attackable: `admin/admin`, debug pages, sample keys. The unmodified standard is a documented
  flaw (A05).
- **You are told "this URL is handled internally by the server".** Feed it `169.254.169.254` or
  `file:///etc/passwd` (SSRF, A10): the server requests *for you* what you cannot reach. Its trust
  in the URL is the flaw.
- **You are told "we use a well-known, proven library".** Proven yesterday ≠ up to date today. An
  obsolete version carries public CVEs (A06); Log4Shell was "well-known and proven".

> **Principle.** The OWASP Top 10 is not a list of tricks, it is the **statistical proof** that the
> same mistakes recur everywhere: trusting the input (injection), the interface (access control),
> the default config (misconfiguration), a supplied URL (SSRF), an obsolete dependency (components).
> Each category is a variation of a single theme: **trust granted without verification**. The
> operator walks the Top 10 like a checklist of misplaced trust; it is offensive web's treasure map,
> and the defender's to-do list.

---

## Key takeaways

1. **The OWASP Top 10** is the reference map of web flaws — the systematic audit grid.
2. **A01 Access Control** (the #1): IDOR, direct URL/API access the interface hid.
3. **A03 Injection**: input interpreted as code (SQLi, XSS, commands) — one cause, one fix.
4. **A05/A06**: default config and obsolete components — the most cost-effective hunting ground.
5. **A10 SSRF**: force the server to request (`169.254.169.254` → cloud keys).
6. **IAAA**: identification, authentication, authorization, accounting — each link fallible.
7. Each category = **trust granted without verification**.

---

## See also

- [[16-web-fundamentals]] — IDOR, parameter forcing, security headers
- [[17-web-javascript]] and [[18-web-sql-injection]] — the injections (A03)
- [[11-cloud-fundamentals]] — SSRF to metadata (A10)
- [[09-networking-nmap]] — detecting vulnerable components (A06)
- [[31-notable-exploits]] — Log4Shell, a textbook case of A06
- [[25-logs-and-siem]] — logging (A09, the IAAA's accounting)
- Room notes: [[../rooms/owasp-top-10-iaaa]], [[../rooms/owasp-top-10-design-flaws]], [[../rooms/owasp-top-10-data-handling]]
