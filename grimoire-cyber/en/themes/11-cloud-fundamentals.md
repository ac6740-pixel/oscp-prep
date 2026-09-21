---
title: "Cloud — Security Fundamentals"
theme: "Access"
level: "Intermediate"
language: en
related_rooms:
  - "Cloud Security Fundamentals"
tags: [cloud, iam, s3, bucket, metadata, imds, ssrf, aws, azure, shared-responsibility]
updated: 2026-09-20
---

# Cloud — Security Fundamentals

> **In one sentence.** The cloud did not remove servers — it put them at someone else's
> place, driven by **identities** and **APIs**. The attack surface has shifted: fewer classic
> software flaws, far more **misconfigurations** (a public storage, an over-broad permission,
> a chatty metadata service). The cloud punishes negligence at an unprecedented scale.

**Guiding analogy.** A classic data centre is a house you own: you manage everything, walls
included. The cloud is a rental building run by a landlord (AWS, Azure, GCP): they maintain
the structure, the electricity, the building's security — but **what happens in your flat, and
who has the keys, is on you**. Almost every cloud leak comes from tenants who left their door
open, not from a break-in of the building.

---

## 1. The service models — who manages what

The cloud varies by **what the provider manages for you**:

| Model | The provider manages | You manage | Example |
|---|---|---|---|
| **IaaS** (Infrastructure) | Hardware, virtualisation, network | OS, apps, data | AWS EC2, Azure VM |
| **PaaS** (Platform) | + OS, runtime | Apps, data | App Engine, Heroku |
| **SaaS** (Software) | Almost everything | Your data and access | Gmail, Microsoft 365 |

**Shared responsibility** is THE founding concept: the higher you go toward SaaS, the more the
provider does — but **the security of your data and your access always stays your
responsibility**. "It's in the cloud, so it's secure" is a misreading: the landlord secures
the building, never the contents of your safe.

---

## 2. IAM — identities, the real perimeter

In the cloud there is no more physical wall: **identity is the perimeter**. **IAM** (*Identity
and Access Management*) defines who (user, service, machine) can do what (permissions) on
which resources.

| Notion | Role |
|---|---|
| **User / Role** | A human identity, or an identity assumed by a machine/service |
| **Policy** | The document granting permissions |
| **Access key** | The API's equivalent of a username/password (never to be exposed) |
| **Principle of least privilege** | Grant only the strict minimum — rarely respected |

> **Think like an operator — IAM, the key to the cloud kingdom.** Compromising an identity
> means inheriting all its permissions. Three recurring leads:
> - **Exposed access keys** in a public Git repo, a `.env` file, a Docker image, a
>   `~/.aws/credentials` — the most common leak.
> - **Over-broad policies** (`"Action": "*"`, `"Resource": "*"`) that turn a harmless role
>   into an administrator.
> - **IAM privilege escalation**: a role allowed to modify policies can grant itself more
>   rights. You enumerate with tools like **pacu** (the "Metasploit of the cloud") or
>   **ScoutSuite**.
>
> In the cloud you do not "hack" a server — you **become** an identity and use its legitimate
> rights.

---

## 3. Storage — buckets, the king leak

Object storage (**S3** on AWS, *Blob* on Azure, *Cloud Storage* on GCP) stores files in
**buckets**. It is the number-one source of data leaks of the decade.

> **Think like an operator — public buckets.** A bucket misconfigured as **public** exposes
> all its contents to anyone who knows (or guesses) its name. Millions of personal records
> have leaked this way. Enumeration is trivial:
> - Guess or list bucket names (`company-backup`, `company-dev`).
> - Test anonymous access: `aws s3 ls s3://bucket --no-sign-request`.
> - Retrieve: `aws s3 sync s3://bucket . --no-sign-request`.
>
> The `--no-sign-request` says "I have no identity" — and yet the bucket answers. The "you
> must be authenticated" constraint was never enforced. It is the "disobey" chapter at cloud
> scale.

---

## 4. Cloud networking

The network is rebuilt in software: **VPC** (virtual private cloud), subnets, **security
groups** (the cloud's firewalls, allowing a given port from a given source). The same
principles as chapter 06, but defined by configuration.

> **Think like an operator.** An **over-open security group** (`0.0.0.0/0` on port 22 or 3389)
> exposes SSH/RDP to the whole world — guaranteed brute force. **Flat internal networks** (no
> segmentation) let you, once one machine is compromised, reach everything else. The cloud
> makes the network easy to configure… hence easy to misconfigure.

---

## 5. The metadata service — the hidden treasure

This is **the** cloud specificity to know by heart. Each instance (VM) can query a **metadata
service** (*IMDS*) at a special address, **`169.254.169.254`**, to learn its configuration —
**and retrieve temporary credentials** tied to its IAM role.

```bash
# From an AWS instance: retrieve the attached role's credentials
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/<role>
# → AccessKeyId, SecretAccessKey, Token: the role's keys, served without authentication
```

> **Think like an operator — SSRF + IMDS, the devastating chain.** The address
> `169.254.169.254` requires **no authentication**: it trusts whoever queries it *from the
> instance*. But an **SSRF** flaw (*Server-Side Request Forgery*, see [[21-owasp-top-10]])
> lets you force a vulnerable web server to make a request on its side. So you make it query
> `169.254.169.254` **on your behalf** — and it hands you the **instance's IAM credentials**.
> A simple SSRF on a web app becomes a takeover of the cloud resources. It is the emblematic
> cloud attack (behind the 2019 Capital One breach). The fix is **IMDSv2** (which requires a
> prior token) — provided you enabled it.

---

## 6. Think like an operator — the cloud attack chain

```
1. RECONNAISSANCE   Public buckets, subdomains, keys exposed on GitHub
2. INITIAL ACCESS   Leaked access key, SSRF → IMDS, vulnerable web app
3. IAM ENUMERATION  pacu / ScoutSuite: what permissions does my identity have?
4. ESCALATION       Over-broad policy, modifiable role → more rights
5. MOVEMENT         Flat network, chained roles → other services/accounts
6. EXFILTRATION     Copy the buckets, databases, secrets (Secrets Manager)
7. PERSISTENCE      Create an access key, a discreet IAM user
```

> **The through-line.** In the cloud, the attack follows **identities and APIs**, not ports
> and binaries. You do not run `sudo` — you inherit a role. You do not drop a reverse shell —
> you steal a key and talk to the API from home. The weak link is almost never a software
> flaw: it is a **configuration box** left on "public" or "allow all".

---

## 7. Disobey

- **You are told "it's in the cloud, secured by AWS/Azure".** The provider secures the
  infrastructure, **never** your configuration or your data. Shared responsibility is the
  exact line where their protection ends and your negligence begins.
- **You are told "this bucket is private".** Actually verify it (`--no-sign-request`).
  Thousands of "private" buckets answer a stranger. "Private" is a box, not a guarantee — you
  test it.
- **You are told "this metadata service is internal, unreachable".** An SSRF makes it
  reachable *through* a vulnerable app. The "internal" is protected only as long as nothing
  bridges to it — and a web flaw is that bridge.
- **You are told "you must be authenticated to access the API".** Perhaps — but the
  credentials lie around: in a Git repo, an environment variable, a Docker image, the
  metadata service. You do not break the authentication, you pick up the dropped key.

> **Principle.** The cloud replaced the wall with **configuration** and the password with
> **identity**. Every ticked box is a security assumption; across thousands of resources,
> there is always one wrong. The cloud operator does not look for a deep flaw: they look for
> the forgotten box, the leaked key, the over-powerful role. Configuration negligence is the
> cloud's native vulnerability.

---

## Key takeaways

1. **Shared responsibility**: the provider secures the building, you the contents and the
   keys.
2. **Identity is the perimeter**: compromising an identity = inheriting its rights.
3. **Public buckets** = leak #1; `aws s3 ls s3://... --no-sign-request` to test.
4. **`169.254.169.254`** (IMDS) serves IAM credentials without authentication.
5. **SSRF → IMDS**: a web flaw becomes a cloud takeover (fix: IMDSv2).
6. **Exposed keys** (Git, `.env`, Docker): the most common access leak.
7. You attack **APIs and identities**, not ports — configuration negligence is the weak link.

---

## See also

- [[21-owasp-top-10]] — SSRF and misconfigurations, in depth
- [[02-linux-users-processes]] — the secrets lying around (`.env`, histories)
- [[06-networking-models-protocols]] — the network the cloud rebuilds in software
- [[30-security-principles]] — least privilege, defence in depth
- Room note: [[../rooms/cloud-security-fundamentals]]
