---
title: "Defence — Logs and SIEM"
theme: "Defence / Blue Team"
level: "Intermediate"
language: en
related_rooms:
  - "Logs Fundamentals"
  - "Introduction to SIEM"
tags: [defence, logs, siem, correlation, detection, splunk, elk, alert, logging]
updated: 2026-09-20
---

# Defence — Logs and SIEM

> **In one sentence.** **Logs** are a system's memory: every login, every command, every error leaves
> a line. The **SIEM** gathers them from everywhere, correlates them and raises alerts. Without logs,
> an intrusion is invisible; without a SIEM, logs are an unreadable ocean. It is the central sensor of
> the whole of chapter 22.

**Guiding analogy.** Each machine keeps its **logbook** (the logs), but scattered, nobody sees the
big picture: the lobby guard does not know what the car-park guard saw. The SIEM is the **control
room** that brings all logbooks onto one wall of screens, sets them side by side, and sounds the
alarm when several innocuous signals, **correlated**, draw an attack. The whole is greater than the
sum of the parts.

---

## 1. What a log is

A **log** is a timestamped record of an event. Almost every component produces them:

| Log source | What it records |
|---|---|
| **System** (`syslog`, journalctl, Event Log) | Boots, services, errors |
| **Authentication** (`auth.log`) | Logins, `sudo`, failures — **crucial** |
| **Web server** (access.log) | Every HTTP request (traces of web attacks) |
| **Firewall / IDS** | Blocked traffic, network alerts |
| **Application** | Business events |
| **Endpoint / EDR** | Processes, connections, behaviours |

A typical log line carries: **when** (timestamp), **who** (user/IP), **what** (the action), **where**
(the system), **result** (success/failure).

> **Think like an operator — logs, the memory the attacker wants to erase.** All of chapter 02 showed
> it: `auth.log` records SSH logins and `sudo`s, `access.log` keeps the injection requests, the history
> holds the commands. The attacker tries to empty them. **But** — and this is the whole point of the
> SIEM — if the logs are **shipped in real time** to a central server, erasing the local copy achieves
> **nothing**: the original is already out of reach. The SIEM turns an erasable trace into permanent
> evidence.

---

## 2. The SIEM — centralise, correlate, alert

A **SIEM** (*Security Information and Event Management*) does three fundamental things:

1. **Collect** — bring logs from **all** sources to a single point.
2. **Normalise** — put them in a common format (a "login failure" is worded differently on Linux,
   Windows, a firewall — the SIEM unifies them).
3. **Correlate and alert** — apply rules that link events and raise an alert.

The best known: **Splunk**, the **ELK** stack (Elasticsearch, Logstash, Kibana), **Wazuh**, Microsoft
Sentinel.

> **Correlation, the real value.** One failed SSH login is innocuous. **A hundred** failures in one
> minute from an IP, **followed by a success**, then a `sudo`, then an outbound connection — that is an
> intrusion. No isolated log says it; their **correlation** screams it. The SIEM is the machine that
> sees the pattern the human eye, drowned in millions of lines, would never see.

---

## 3. The use cases (detection rules)

A **use case** is a detection rule targeting a specific behaviour. Classic examples:

| Use case | What it detects |
|---|---|
| Brute force | N login failures then a success from the same IP |
| Suspicious elevation | An ordinary account suddenly gaining admin rights |
| Impossible travel | Two logins of the same account from two countries in 5 minutes |
| Exfiltration | Abnormal outbound volume, or to an unknown IP |
| Beaconing | Regular connections at a fixed interval (C2, chapter 22) |
| Living off the land | `winword.exe` launching `powershell.exe` (chapter 05) |

> **Think like an operator — writing detection is knowing the attack.** Each use case is the
> **negative** of an offensive technique in the grimoire. To detect brute force (chapter 15), you must
> know what it looks like in the logs. To detect Pass-the-Hash (chapter 04), you must know its
> signature. **The detection engineer thinks like the attacker** — which is why the best defenders have
> a solid offensive background. You only detect well what you know how to do.

---

## 4. Searching the logs

Analysis rests on **querying**. Each SIEM has its language (SPL for Splunk, KQL for Sentinel, Lucene
for ELK), but the logic meets chapter 01's `grep | sort | uniq`:

```
# Splunk (SPL) — top source IPs of login failures
index=auth action=failure | stats count by src_ip | sort -count

# The conceptual command-line equivalent (chapter 01)
grep "Failed password" /var/log/auth.log | awk '{print $11}' | sort | uniq -c | sort -rn
```

> **The bridge with chapter 01.** A SIEM industrialises what `grep`, `awk`, `sort` and `uniq -c` do by
> hand: count, group, rank, surface the anomaly. Whoever masters the Unix pipe instantly grasps a
> SIEM's logic — it is the same reasoning, at another scale.

---

## 5. Disobey (defensive side)

- **You are told "the attacker erased the logs, we'll know nothing".** If a SIEM collected them in real
  time, the erased local copy is irrelevant: the original is at the central. And an emptied `auth.log`
  **is** an alert in itself (a rule detects missing logs).
- **You are told "no alert, so no intrusion".** Maybe no **rule** covers this technique. The absence of
  an alert measures detection coverage, not real security. Threat hunting (chapter 22) looks in the
  logs precisely for what no rule raised.
- **You are told "this log is too large to analyse".** That is exactly the SIEM's role: querying
  targets the line that matters among millions. "Too much data" is only a problem without a correlation
  tool.
- **You are told "every event is normal".** In isolation, yes — it is the **correlated sequence** that
  betrays the attack. The SIEM sees the pattern the separate events hide.

> **Principle.** Logs embody a stubborn truth: a compromised system **remembers** what was done to it,
> in a place the attacker does not fully control. The SIEM industrialises this memory and puts it out of
> reach. Chapter 02's battle — the attacker who erases — is lost in advance against a well-configured
> SIEM: you cannot erase what is already gone elsewhere. Centralised logging is, for a modest cost, one
> of the most decisive defences there is.

---

## Key takeaways

1. **Logs = the system's memory**; `auth.log` (logins, `sudo`) is the crucial source.
2. **The SIEM** collects, normalises, **correlates** and alerts — from all sources to one point.
3. **Correlation** reveals the attack no isolated log shows (100 failures + 1 success + `sudo`).
4. **Use cases** are the negative of offensive techniques: to detect = to know the attack.
5. **SIEM querying** is chapter 01's `grep | sort | uniq -c`, at industrial scale.
6. **Real-time collection** puts logs out of reach of local erasure (chapter 02's battle won in
   advance).
7. No alert ≠ no intrusion: it measures **coverage**, hence threat hunting.

---

## See also

- [[22-defensive-soc]] — the SIEM as the SOC's central sensor
- [[26-defensive-firewall-ids]] — the IDS, a source of SIEM alerts
- [[02-linux-users-processes]] — local logs and anti-forensics
- [[01-linux-command-line]] — `grep`/`sort`/`uniq`, the logic of querying
- [[23-defensive-forensics]] — log forensics
- Room notes: [[../rooms/logs-fundamentals]], [[../rooms/introduction-to-siem]]
