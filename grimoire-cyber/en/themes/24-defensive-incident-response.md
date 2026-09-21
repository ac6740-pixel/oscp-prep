---
title: "Defence — Incident Response"
theme: "Defence / Blue Team"
level: "Intermediate"
language: en
related_rooms:
  - "Incident Response Fundamentals"
tags: [defence, dfir, incident, picerl, nist, containment, eradication, playbook]
updated: 2026-09-20
---

# Defence — Incident Response

> **In one sentence.** Forensics investigates; **incident response** (IR) **acts**. It is the
> organised process from "an alert is confirmed" to "the threat is eradicated and the system
> restored", limiting damage and learning from the event. Facing an intrusion, panic is costly; a
> rehearsed process saves the organisation.

**Guiding analogy.** Incident response is the **firefighters' protocol**. You do not rush into the
flames: you assess (where is it burning?), you **contain** (cut the spread before extinguishing),
you put it out, you check no ember is smouldering, then you repair and learn the lessons.
Extinguishing too fast without containing lets the fire restart elsewhere — the hasty defender's
classic error.

---

## 1. The lifecycle — PICERL

The most-taught framework (close to the NIST model) splits response into **six phases**:

| Phase | Name | In one sentence |
|---|---|---|
| **P** | **Preparation** | Get tools, plans and people **before** the incident |
| **I** | **Identification** | Confirm a real incident is happening (vs false positive) |
| **C** | **Containment** | **Stop the spread** without breaking everything |
| **E** | **Eradication** | Remove the root cause (malware, access, account) |
| **R** | **Recovery** | Bring back into service cleanly, monitor |
| **L** | **Lessons learned** | Analyse, document, improve |

> **The order trap.** The beginner's temptation is to **eradicate** before **containing**: see the
> malware and delete it at once. Mistake. Without prior containment, the attacker, still connected,
> redeploys elsewhere, erases their traces, or triggers a destructive payload in retaliation. You
> **contain first** (isolate the machine from the network), understand the scope, **then** eradicate.
> The right order is half the job.

---

## 2. The phases in detail

**Preparation** — the only phase that happens **before**. Without it, all the rest improvises:
designated team, written procedures (*playbooks*), ready tools, tested backups, logging in place
(chapter 25). *"You don't build the fire station during the fire."*

**Identification** — telling the real from the false (the SOC's triage, chapter 22). What is the
extent? Which systems, which data, which entry vector? You qualify the severity.

**Containment** — two stages: **short-term** containment (isolate the machine from the network
immediately) then **long-term** (temporary fixes to keep operating). Goal: **prevent the spread**
without destroying the evidence (chapter 23).

**Eradication** — remove the root cause: the malware, **all** the attacker's access (added SSH keys,
created accounts, persistence services — chapters 02-04), the exploited vulnerability. Missing **a
single** persistence point = the attacker returns.

**Recovery** — restore from **clean** backups, bring back into production gradually, and **closely
monitor** the attacker's return.

**Lessons learned** — the post-mortem meeting: what worked, what was missing, how to detect earlier
next time. It feeds the **Preparation** of the next cycle — the loop closes.

---

## 3. Think like an operator — containment vs persistence

The whole offensive grimoire built **persistence** (chapters 02-04): SSH keys, services, scheduled
tasks, hidden accounts, Golden Ticket. Incident response is the battle to **dislodge it entirely**.

> **The eradication vs persistence duel.** The attacker planted **several** backdoors precisely to
> survive a partial eradication: if the defender removes the obvious malware but forgets the SSH key
> in `authorized_keys` or the "update.service" systemd service, the attacker **returns the next
> day**. That is why eradication demands the exhaustive enumeration of every possible persistence
> mechanism — the same list that served to plant them. The defender who read chapters 02-04 knows
> **where** to look for the backdoors. Often, the only truly safe eradication is a **complete rebuild**
> from a clean image.

---

## 4. Playbooks and automation (SOAR)

A **playbook** is a procedure written in advance for a type of incident (ransomware, phishing,
account compromise): who does what, in what order. **SOAR** (*Security Orchestration, Automation and
Response*) automates these responses (isolate an endpoint, block an IP, disable an account) to win
the minutes that count.

> **Why speed is everything.** Between initial access and exfiltration or encryption, only **minutes**
> may pass (modern ransomware). A rehearsed playbook and a SOAR that automatically isolates a machine
> on the first confirmed alert turn a catastrophe into a contained incident. Preparation, again and
> always.

---

## 5. Disobey (defensive side)

- **You are told "we see the malware, let's delete it right away".** No: you **contain first**.
  Eradicating before containing alerts the connected attacker and destroys evidence. The instinct to
  erase fast is the error.
- **You are told "the malware is deleted, the incident is closed".** Did you remove **all** the
  persistence? The SSH key, the service, the hidden account, the cron job? One missed and the attacker
  returns. "Cleaned" is not "eradicated".
- **You are told "we restored, all is fixed".** Restored from which backup? If it is later than the
  compromise, it contains the backdoor. You need an **earlier, verified** image, and to watch for the
  return.
- **You are told "no need to unplug, we'll just shut the machine down".** Shutting down destroys the
  RAM (chapter 23) — evidence and fileless malware lost. You **isolate from the network** (unplug)
  without shutting down, to preserve the volatile state.

> **Principle.** Incident response is a direct confrontation with everything the offensive grimoire
> built: stealth, multiple persistence, exfiltration speed. The defender wins by **process** — the
> right order (contain before eradicate), thoroughness (hunt **every** backdoor), preparation
> (playbooks, clean backups) — not by haste. Against a methodical attacker, only a methodical defence
> holds. Panic is the attacker's ally.

---

## Key takeaways

1. **PICERL**: Preparation, Identification, Containment, Eradication, Recovery, Lessons learned.
2. **Contain BEFORE eradicating**: otherwise the attacker redeploys and erases their traces.
3. **Preparation** = the only before-phase: playbooks, tested backups, logging.
4. **Exhaustive eradication**: remove **all** persistence (chapters 02-04), not just the visible
   malware.
5. **Recovery** from an **earlier, clean** backup, then close monitoring.
6. **Playbooks + SOAR**: speed is decisive (ransomware strikes in minutes).
7. **Isolate from the network without shutting down**: preserve the RAM (evidence, fileless).

---

## See also

- [[22-defensive-soc]] — the identification (triage) that triggers IR
- [[23-defensive-forensics]] — the investigation that accompanies the response
- [[02-linux-users-processes]], [[04-windows-fundamentals]] — the persistence to eradicate
- [[25-logs-and-siem]] — the logging that makes IR possible
- [[30-security-principles]] — preparation, resilience
- Room note: [[../rooms/incident-response-fundamentals]]
