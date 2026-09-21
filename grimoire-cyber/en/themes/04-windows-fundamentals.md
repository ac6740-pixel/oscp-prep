---
title: "Windows — Fundamentals, Security and Active Directory"
theme: "Systems / Windows"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Windows Fundamentals 1"
  - "Windows Fundamentals 2"
  - "Windows Fundamentals 3"
tags: [windows, ntfs, registry, uac, sid, defender, bitlocker, active-directory, kerberos]
updated: 2026-09-20
---

# Windows — Fundamentals, Security and Active Directory

> **In one sentence.** Linux dominates servers, but **Windows rules workstations and
> enterprise networks**. That is where humans, their passwords and their admin rights live —
> and it is almost always through a Windows workstation, then through **Active Directory**,
> that one takes over an entire organisation.

**Guiding analogy.** If a Linux machine is a ship (chapter 01), an enterprise Windows
network is a **fortified city**. Each workstation is a house; the **domain controller**
(Active Directory) is the town hall that issues every inhabitant's identity papers. Taking a
house is useful; taking the town hall is taking the city. All offensive art on Windows bends
toward the town hall.

---

## 1. Editions and architecture

Windows comes in **Home**, **Pro**, **Enterprise**, **Education** editions, and **server**
versions (Windows Server). In enterprises it is **Pro/Enterprise** — the only ones able to
join an Active Directory **domain**, which is what makes them interesting to the attacker.

Two structural notions:

- **The NT kernel**: the system's core, like the Linux kernel but proprietary.
- **The SYSTEM account**: the Windows equivalent of root — even more powerful than
  Administrator. Many services run as `NT AUTHORITY\SYSTEM`. **Getting SYSTEM is the
  ultimate goal on a Windows machine.**

| Windows | Linux (conceptual equivalent) |
|---|---|
| `NT AUTHORITY\SYSTEM` | root (UID 0) — and beyond |
| `Administrator` | a user in the `sudo` group |
| Registry | `/etc` (centralised configuration) |
| Services | daemons / systemd |
| `C:\Windows\System32` | `/usr/bin` + `/etc` mixed |
| Active Directory | LDAP + Kerberos + centralised management |

---

## 2. The filesystem: NTFS and System32

Windows uses **NTFS** (*New Technology File System*). Unlike Linux, it starts from **drive
letters** (`C:`, `D:`) rather than a single root. The separator is the **backslash** `\`
(not `/`).

Folders to know:

| Path | Role | Interest to the operator |
|---|---|---|
| `C:\Windows\System32` | The system core: binaries, DLLs, config | Where `cmd`, `powershell`, the LOLBAS tools live |
| `C:\Windows\System32\config\SAM` | Local accounts database (hashes) | The target — equivalent of `/etc/shadow` |
| `C:\Users\<name>` | User profiles | Documents, `AppData`, secrets |
| `C:\Users\<name>\AppData` | Application data (hidden) | Tokens, histories, stored credentials |
| `C:\Windows\Temp`, `%TEMP%` | Temporary files | The attacker's drop zone |
| `C:\ProgramData` | Data shared between users | Often poorly protected |

> **The System32 trap.** Counter-intuitively, **`System32` holds the 64-bit binaries**,
> while `SysWOW64` holds the 32-bit ones. A treacherous historical naming — never confuse
> them.

> **Think like an operator — Alternate Data Streams (ADS).** NTFS can hide data in
> **alternate streams** attached to a file, invisible in Explorer and even to a normal
> `dir`:
>
> ```cmd
> echo malicious_payload > file.txt:hidden.exe   :: hide
> dir /R                                          :: REVEAL the ADS
> ```
>
> A classic **malware concealment** technique — and a fine illustration of the "disobey"
> principle: what Explorer does not show still exists.

---

## 3. Accounts, SID and the SAM file

Each Windows account is identified not by a name but by a **SID** (*Security Identifier*), a
long unique string:

```
S-1-5-21-1004336348-1177238915-682003330-1013
                                            └─┬─┘
                                              └── RID (Relative ID)
```

The **RID** at the end of the SID is telling: **`500` = the built-in Administrator
account**, `501` = Guest, and user accounts start at `1000`. Spotting a RID 500 means
spotting the administrator — whatever name it was given.

**The hashes live in the SAM database** (`C:\Windows\System32\config\SAM`), locked while the
system runs. It is extracted via dedicated techniques (mimikatz, `reg save`, copy via Volume
Shadow Copy). These **NTLM** hashes can be cracked (see [[15-crypto-password-cracking]]) —
or **replayed as-is** without cracking (*Pass-the-Hash*).

> **Think like an operator — Pass-the-Hash.** On Windows, for many protocols, **the NTLM
> hash *is* the password**: you do not need to decrypt it, you send it directly to
> authenticate. Stealing a hash is enough to impersonate the user. It is a historic design
> flaw of the protocol — a textbook case from [[14-crypto-hashing]].

---

## 4. UAC — User Account Control

**UAC** (*User Account Control*) is the "Do you want to allow this app to make changes?"
prompt. Even an administrator works by default with a **restricted token**; UAC is the step
to cross to use their full rights.

> **Think like an operator — UAC bypass.** UAC is **not** a strict security boundary
> (Microsoft says so itself). Many **auto-elevating system binaries** (`fodhelper.exe`,
> `eventvwr.exe`) allow going from restricted admin to full admin **without triggering the
> prompt** — the *UAC bypass*. The "do you want to allow?" message assumes the user always
> goes through the door; the operator enters through the auto-elevating window.

---

## 5. The Windows registry

The **registry** is the central hierarchical database of all Windows configuration — the
equivalent of `/etc` on Linux, but unified. You explore it with `regedit` or on the command
line with `reg`.

The five root hives:

| Hive | Contents |
|---|---|
| `HKEY_LOCAL_MACHINE` (HKLM) | **Machine** configuration (all users) |
| `HKEY_CURRENT_USER` (HKCU) | Current **user** configuration |
| `HKEY_CLASSES_ROOT` | File associations |
| `HKEY_USERS` | All users' profiles |
| `HKEY_CURRENT_CONFIG` | Current hardware profile |

> **Think like an operator — the registry as a persistence spot.** The `Run` keys are the
> first reflex of an attacker wanting to survive a reboot:
>
> ```cmd
> reg query HKLM\Software\Microsoft\Windows\CurrentVersion\Run
> reg query HKCU\Software\Microsoft\Windows\CurrentVersion\Run
> ```
>
> Any program listed here starts **automatically** at logon. Adding your payload there =
> persistence. It is also the first key an analyst inspects. The registry also stores
> **credentials** (saved sessions, VNC, PuTTY) and the `AlwaysInstallElevated` keys — a
> direct escalation vector.

---

## 6. Built-in Windows security

Windows ships a whole defensive stack you must know — to use on defence, and to bypass on
offence.

| Mechanism | Role | Offensive reading |
|---|---|---|
| **Microsoft Defender** | Built-in antivirus/EDR | To evade (obfuscation, in-memory loading, AMSI bypass) |
| **Windows Firewall** | Inbound/outbound network filtering | Can block a reverse shell — pick an allowed port (443) |
| **SmartScreen** | File/URL reputation | Blocks unknown downloaded executables |
| **BitLocker** | Full disk encryption | Protects data at rest (physical theft) |
| **Volume Shadow Copy (VSS)** | Disk snapshots | **Abused** to copy locked files (SAM, NTDS.dit) |
| **UAC** | Controlled elevation | Bypassable (§4) |

> **Think like an operator — VSS turned against the system.** The *Volume Shadow Copy
> Service* is meant to make backups by creating consistent snapshots. But a snapshot
> contains a copy of files normally **locked** — including the SAM database and, on a domain
> controller, the **`NTDS.dit`** that holds *every* hash in the domain. `vssadmin` or
> `ntdsutil` extract these treasures. A backup tool becomes a hash-exfiltration tool.

> **AMSI and evading Defender.** The **AMSI** (*Antimalware Scan Interface*) lets Defender
> inspect PowerShell scripts **at execution time**, even obfuscated. Bypassing it (an
> in-memory AMSI patch) is an almost mandatory step of any offensive PowerShell use — see
> [[05-windows-powershell]].

---

## 7. Active Directory — the heart of the enterprise network

This is **the** Windows topic that matters in offensive security. **Active Directory (AD)**
is the centralised directory that manages, for a whole organisation, the **users**, the
**machines**, the **groups** and the **policies**. The server hosting it is the **domain
controller** (DC).

**Analogy.** AD is a country's civil registry. Every citizen (user) and every vehicle
(machine) is registered in it. The domain controller issues ID cards and checks who may
enter where. **Whoever controls the registry controls the country** — hence the attacker's
obsession with the DC.

### 7.1 The essential vocabulary

| Term | Definition |
|---|---|
| **Domain** | A set of objects (users, machines) under common administration |
| **Domain controller (DC)** | The server hosting AD and authenticating everyone |
| **OU** (*Organizational Unit*) | A logical folder to organise and delegate (e.g. "Accounting") |
| **GPO** (*Group Policy Object*) | A policy applied to OUs: passwords, restrictions, scripts |
| **Tree / Forest** | Groupings of domains; the **forest** is the ultimate security boundary |
| **Trust** | A relationship letting one domain trust another |
| **NTDS.dit** | AD's database on the DC — holds **every hash in the domain** |

### 7.2 Authentication: NTLM and Kerberos

Two protocols coexist:

- **NTLM**: old, challenge-response. Vulnerable to *Pass-the-Hash* and *NTLM relay*.
- **Kerberos**: modern, **ticket**-based. The user obtains a *ticket* (TGT) from the DC,
  which they present to access services. More secure, but the target of specific attacks.

> **Think like an operator — the Kerberos family.** Kerberos attacks are the daily bread of
> an AD pentest:
> - **Kerberoasting**: request service tickets for service accounts, then crack their hash
>   offline (often weak passwords).
> - **AS-REP Roasting**: target accounts without Kerberos pre-authentication.
> - **Pass-the-Ticket**: replay a stolen ticket.
> - **Golden Ticket**: with the `krbtgt` account's hash (obtained by compromising the DC),
>   forge tickets **valid for anyone, indefinitely**. It is the master key to the whole
>   kingdom.

### 7.3 The typical AD attack path

```
1. INITIAL ACCESS    Phishing / vulnerable service → a plain user account
2. RECONNAISSANCE    BloodHound maps the domain: who is admin of what
3. LATERAL MOVEMENT  Pass-the-Hash, password reuse → other machines
4. ESCALATION        Kerberoasting, abusive GPO, weak ACLs → a privileged account
5. DOMINATION        DC compromise → NTDS.dit → all hashes → Golden Ticket
6. PERSISTENCE       Golden Ticket, hidden account: keep the domain "forever"
```

> **BloodHound**, the game-changing tool: it models AD as a **graph** and automatically
> computes *the shortest path* from a random account to "Domain Admin". It materialises the
> weakest-link principle: in a real AD, there is almost always a chain of misconfigured
> rights leading to the top.

---

## 8. Think like an operator — the Windows synthesis

| Goal | On the machine | In the domain |
|---|---|---|
| Who am I? | `whoami /priv`, `whoami /groups` | `whoami /fqdn` |
| Steal credentials | SAM, mimikatz, LSASS in memory | Kerberoasting, NTDS.dit |
| Escalate | UAC bypass, weak service, `AlwaysInstallElevated` | abusive ACL/GPO, delegation |
| Move | — | Pass-the-Hash, Pass-the-Ticket, PsExec |
| Dominate | SYSTEM | DC compromise → krbtgt |
| Persist | `Run` key, scheduled task, service | Golden Ticket, ghost account |

The through-line: on Windows, **you rarely steal a cleartext password**. You steal
**hashes** and **tickets**, and you **replay** them. Password strength poorly protects a
system where the hash is enough to authenticate.

---

## 9. Disobey

- **You are told "this file does not exist" (Explorer).** An ADS, a hidden file, a system
  attribute: Explorer *chooses* not to show it. `dir /A /R` does not choose — it shows
  everything.
- **You are told "you are not an administrator".** You may be half one (restricted UAC
  token), and an auto-elevating binary gives you the other half without asking.
- **You are told "the password is strong".** On Windows, you do not always crack the
  password: the replayed **hash** (Pass-the-Hash) or the stolen **ticket**
  (Pass-the-Ticket) open the door without ever knowing the secret. You attack the password's
  *representation*, not the password.
- **You are told "Defender protects the machine".** Defender inspects what passes through
  the channels it watches. Loading code **in memory**, patching AMSI, living off the
  system's legitimate binaries (*LOLBAS*): you operate in its blind spots.
- **You are told "this service account is harmless".** A Kerberoastable service account with
  a weak password is a gaping breach into the domain. The harmless is often the weak link.

> **Principle.** Enterprise Windows is a house of cards of **trusts**: the machine trusts the
> domain, the domain trusts its controllers, the protocols trust hashes and tickets. The
> operator does not break the walls — they exploit the miscalibrated **trust relationships**.
> That is why BloodHound maps *paths*, not walls.

---

## Key takeaways

1. **SYSTEM > Administrator**: SYSTEM is the true "root" of Windows.
2. **RID 500** = the built-in Administrator account, whatever its name.
3. **The SAM database** (local accounts) and **NTDS.dit** (domain) hold the hashes — the
   supreme targets.
4. **The hash is enough**: Pass-the-Hash / Pass-the-Ticket bypass cracking.
5. **The registry** (`Run` keys) and **scheduled tasks** are the persistence spots.
6. **Active Directory** is the final goal: compromising the **domain controller** is owning
   the whole organisation.
7. **BloodHound** automatically finds the weakest-link path to "Domain Admin".

---

## See also

- [[05-windows-powershell]] — the command line and offensive PowerShell
- [[14-crypto-hashing]] — NTLM, Pass-the-Hash in depth
- [[15-crypto-password-cracking]] — cracking SAM/NTDS hashes
- [[01-linux-command-line]] — the Linux counterpart (comparing the models)
- Room notes: [[../rooms/windows-fundamentals-1]], [[../rooms/windows-fundamentals-2]], [[../rooms/windows-fundamentals-3]]
