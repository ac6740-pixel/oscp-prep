---
title: "Defence — Digital Forensics"
theme: "Defence / Blue Team"
level: "Intermediate"
language: en
related_rooms:
  - "Digital Forensics Fundamentals"
tags: [defence, forensics, dfir, volatility, evidence, chain-of-custody, timeline, memory]
updated: 2026-09-20
---

# Defence — Digital Forensics

> **In one sentence.** Digital forensics is the **after-the-fact investigation**: reconstructing what
> happened on a system from the traces left, while preserving the evidence so it holds up in court.
> It is the exact mirror of offensive anti-forensics (chapter 02): where the attacker erases, the
> analyst reconstructs.

**Guiding analogy.** The forensic analyst is the **medical examiner** of the digital crime scene.
They do not chase the culprit live (that is incident response, chapter 24): they arrive afterwards,
photograph everything **before touching it**, collect the evidence in the right order — from most
fragile to most stable — and reconstruct the sequence. Evidence poorly collected is evidence lost,
in cybersecurity as in criminal law.

---

## 1. The inviolable principles

All forensics rests on two absolute rules:

1. **Preserve the original.** You **never** work on the original data, but on a **bit-for-bit copy**
   (*image*). All analysis happens on the copy; the original is sealed.
2. **Prove integrity.** You compute the **hash** (chapter 14) of the evidence at seizure, and
   re-verify it afterwards: if the hash matches, the evidence was not altered. It is the direct
   forensic application of chapter 14.

**The chain of custody** documents **who** touched the evidence, **when** and **why**, without
interruption. A break in this chain makes the evidence inadmissible — the legal detail that
invalidates an entire investigation.

---

## 2. The order of volatility — collecting in the right order

Data disappears at different speeds. You collect **from most volatile to most durable**, or you lose
the ephemeral while dealing with the permanent:

| Order | Source | Lifespan | Contains |
|---|---|---|---|
| 1 | **Registers, CPU cache** | Nanoseconds | Uncapturable in practice |
| 2 | **RAM** | Until shutdown | **Processes, keys, passwords, in-memory malware** |
| 3 | **Network state** | Seconds-minutes | Active connections, ARP tables |
| 4 | **Running processes** | Variable | What is executing |
| 5 | **Disk** | Durable | Files, logs, artefacts |
| 6 | **Backups, archives** | Very durable | The history |

> **Think like an operator — RAM first, the ephemeral treasure.** Memory holds what the disk will
> never see: **malware that runs only in memory** (chapters 05, 10), **encryption keys** in
> cleartext, decrypted passwords, active C2 connections. Turning off the machine destroys all of it.
> Hence the rule: **capture the RAM before unplugging** (*memory dump*), with tools like
> **Volatility**. It is precisely why the attacker favours in-memory execution — so their trace dies
> at shutdown, if the analyst was not fast enough.

---

## 3. The main domains

| Domain | Object | Tools |
|---|---|---|
| **Disk forensics** | Files, filesystems, deleted | Autopsy, Sleuth Kit, FTK |
| **Memory forensics** | The captured RAM | **Volatility** (chapter 28) |
| **Network forensics** | Captured traffic | Wireshark, tcpdump (chapter 08) |
| **Log forensics** | The logs | SIEM, grep (chapters 02, 25) |

> **Memory forensics, queen of malware analysis.** Volatility exhumes from captured RAM the hidden
> processes (`pstree`, `psscan`), network connections (`netscan`), injected code (`malfind`), typed
> commands. Malware that hides perfectly on disk (*fileless*) is **naked** in memory, because it must
> execute somewhere. It is the direct bridge to chapter [[28-malware-static-analysis]].

---

## 4. Artefacts — where traces hide

An **artefact** is a trace left by activity, often without the user's knowledge. The defender knows
where to look for them — and the attacker, where to erase them:

| System | Telling artefacts |
|---|---|
| **Linux** | `~/.bash_history`, `/var/log/auth.log`, recent files, cron, `/tmp` |
| **Windows** | Registry (`Run` keys), event logs, *Prefetch*, *ShellBags*, `NTUSER.DAT` |
| **Browser** | History, cache, cookies, downloads |
| **File metadata** | MAC dates (Modified, Accessed, Created), author, a photo's GPS |

> **Think like an operator — MAC timestamps and *timestomping*.** Every file carries **dates**:
> modified, accessed, created (*MAC times*). They let the analyst build a **timeline** — the
> chronology of the intrusion. The attacker tries to forge them (`touch -r`, chapter 02: the
> *timestomping*). But the forensic counter is subtle: the `ctime` (metadata change) is harder to
> forge than the `mtime`, and the **filesystem journal** (MFT on NTFS) often keeps a trace of the
> manipulation. A lie about one date creates another somewhere else.

---

## 5. The timeline — reconstructing the sequence

The central deliverable: an ordered **chronology** of every event (file creation, connections,
executions, logs), correlating artefacts from all sources into a coherent narrative.

```
10:02  SSH login from 45.155.x.x (auth.log)
10:03  Creation of /tmp/linpeas.sh (MAC times)
10:05  Key added to authorized_keys (mtime)        ← persistence!
10:07  New systemd service "update.service"        ← persistence!
10:12  Outbound connection to 45.155.x.x:443       ← C2 (netflow)
```

> **The timeline unmasks the attacker.** Linked, the artefacts tell the story each isolated trace
> hid: the entry, the escalation, the persistence (chapters 02-03), the exfiltration. It is the exact
> negative of the grimoire's attack chain — the defender retraces the thread the attacker unwound.

---

## 6. Disobey (defensive side)

- **You are told "the file was deleted, the evidence is lost".** On Linux as on Windows, `rm`/`del`
  often only removes the **reference**; the data stays on disk until overwritten (*data carving*,
  recovery). "Deleted" does not mean "erased".
- **You are told "the attacker wiped the logs".** The emptiness **is** evidence: a suddenly empty
  `auth.log` screams "tampering". And logs are often already replicated to a **SIEM** (chapter 25)
  out of the attacker's reach. Erasing the local copy does not destroy the original.
- **You are told "these dates prove the file is old".** Check the `ctime` and the MFT, not only the
  displayed `mtime`: timestomping leaves inconsistencies. Evidence that looks too clean is suspect.
- **You are told "the machine is off, nothing more to get".** The disk holds a great deal (artefacts,
  deleted files, registry). You lost the RAM, not the investigation. And a VSS snapshot (chapter 04)
  sometimes contains an intact earlier state.

> **Principle.** Forensics is the revenge of the **persistence of traces** on the illusion of
> erasure. The attacker believes they vanish; but every action leaves an imprint at a level they do
> not control — the RAM they did not clean, the `ctime` they could not forge, the log already gone to
> the SIEM, the "deleted" file still on disk. The methodical analyst always reconstructs more than
> the attacker thinks they left. Erasing perfectly is nearly impossible — that is the defender's
> hope.

---

## Key takeaways

1. **Two absolute rules**: never touch the original (bit-for-bit copy); prove integrity by **hash**
   (chapter 14).
2. **Chain of custody**: who, when, why — a break invalidates the evidence.
3. **Order of volatility**: capture the **RAM before shutdown** (processes, keys, fileless malware).
4. **Volatility** exhumes from memory what the disk does not show — the bridge to malware analysis.
5. **Artefacts**: `bash_history`, registry, Prefetch, MAC times, browser history.
6. **Timeline**: correlate traces into a chronology that unmasks the attack chain.
7. Timestomping and erasure leave **inconsistencies**; erasing perfectly is nearly impossible.

---

## See also

- [[24-defensive-incident-response]] — what you do with the investigation (contain, eradicate)
- [[28-malware-static-analysis]] — Volatility, analysing the malware found
- [[08-networking-traffic-analysis]] — network forensics (captures)
- [[02-linux-users-processes]] — offensive anti-forensics (the other side)
- [[14-crypto-hashing]] — the hash that proves evidence integrity
- Room note: [[../rooms/digital-forensics-fundamentals]]
