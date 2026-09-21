---
title: "Defence — Defensive Security and the SOC"
theme: "Defence / Blue Team"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Defensive Security Intro"
  - "SOC Fundamentals"
tags: [defence, blue-team, soc, siem, edr, detection, triage, alert, mitre]
updated: 2026-09-20
---

# Defence — Defensive Security and the SOC

> **In one sentence.** Until now the grimoire attacked; this theme **defends**. Defensive security
> (*blue team*) is about **detecting, analysing and responding** to the intrusions the previous
> twenty-one chapters knew how to run. Understanding the attack is the best school of defence — and
> vice versa: every offensive technique leaves a trace the defender learns to see.

**Guiding analogy.** If the attacker is the burglar (the whole grimoire so far), the SOC is the
building's **surveillance centre**: cameras (sensors) everywhere, screens (SIEM) where alerts come
in, agents (analysts) who sort the signals, tell the neighbourhood cat from the real intruder, and
trigger the response. Defence is not a wall — it is **organised vigilance**.

---

## 1. Offensive vs defensive — the two halves of the trade

| | Red team (offensive) | Blue team (defensive) |
|---|---|---|
| Goal | Find and exploit flaws | Detect, prevent, respond |
| Posture | You only need **one** flaw | You must cover **every** door |
| Tools | Nmap, Burp, Metasploit… | SIEM, IDS, EDR, forensics |
| Mindset | "How do I get in?" | "How do I see them get in?" |

> **The founding asymmetry.** The attacker needs only **one** weak point; the defender must hold
> them **all**. This imbalance is what makes detection so crucial: you cannot prevent everything, so
> you bet on **seeing quickly** what got through. The defender who read the offensive chapters knows
> *where* to look — which is why the two halves are inseparable.

---

## 2. The SOC — Security Operations Center

A **SOC** (*Security Operations Center*) is the team (and the platform) that **continuously
monitors** the information system to detect and handle incidents. It often runs 24/7, in tiers:

| Tier | Role |
|---|---|
| **Tier 1 — Triage** | Sort the alerts: which are real? Discard false positives |
| **Tier 2 — Investigation** | Analyse confirmed alerts in depth |
| **Tier 3 — Hunting (*threat hunting*)** | Proactively look for undetected threats |
| **Detection engineering** | Write and refine the detection rules |

> **Think like an operator — triage is the battlefield.** A SOC drowns in alerts, the vast majority
> of which are **false positives**. Tier 1's real work is telling noise from signal — and that is
> precisely the flaw the attacker exploits: **drowning** the malicious action in normal noise. A
> slow scan (`-T2`, chapter 09), a shell on port 443 (chapter 10), LOLBAS (chapter 05): all aim to
> **look like background noise**. Mature defence therefore invests in noise reduction as much as in
> detection.

---

## 3. The sensors — where alerts come from

The SOC sees through **sensors** spread across the IS:

| Sensor | What it sees | Related chapter |
|---|---|---|
| **SIEM** | Aggregates and correlates **all logs** | 25 |
| **IDS/IPS** | Suspicious **network traffic** (signatures) | 26 |
| **EDR** (*Endpoint Detection & Response*) | The behaviour of **endpoints** (processes, memory) | 04, 05 |
| **Antivirus / Defender** | Known malicious files | 04 |
| **Authentication logs** | Logins, `sudo`, failures | 02 |

> **EDR, the modern attacker's nightmare.** EDR does not look for file signatures (bypassable,
> chapter 28) but for **behaviours**: a `winword.exe` launching `powershell.exe` opening a network
> connection = a suspicious chain, even if each link is "legitimate". That is why modern offence
> bets on *living off the land* (chapters 02, 05) and in-memory execution — so the **chain** looks
> normal.

---

## 4. Detection — signatures, anomalies, behaviours

Three main approaches, complementary:

| Approach | Principle | Strength / weakness |
|---|---|---|
| **Signature-based** | Recognise a **known** malicious pattern | Precise, but blind to the new (0-day) |
| **Anomaly-based** | Spot what deviates from the **norm** | Detects the unknown, but noisy (false positives) |
| **Behaviour-based** | Recognise a suspicious **chain** of actions | The heart of modern EDR |

> **Think like an operator — beaconing.** Malware contacting its C2 (chapter 28) often does so at a
> **regular interval** (every 60 s). This too-perfect regularity is an anomaly: no human browses
> with such metronomy. The defender hunts it in the network logs (chapter 08). The attacker counters
> by **randomising** the interval (*jitter*). A permanent race between the regularity that betrays
> and the randomness that camouflages.

---

## 5. MITRE ATT&CK — the common language of threat

**MITRE ATT&CK** is the reference matrix cataloguing attackers' **tactics** (the *why*: initial
access, persistence, exfiltration…) and **techniques** (the *how*), observed in the real world.

```
TACTIC (the goal)        e.g. Persistence
   └── TECHNIQUE (the method)   e.g. T1053 Scheduled Task/Job
          └── SUB-TECHNIQUE     e.g. T1053.005 (schtasks)
```

> **Think like an operator — ATT&CK links attack and defence.** Every offensive move in the grimoire
> has an ATT&CK ID: the added SSH key (chapter 02) = Persistence, Pass-the-Hash (chapter 04) =
> Lateral Movement, the reverse shell (chapter 10) = Command & Control. The SOC uses ATT&CK to **map
> what it can detect** and spot its blind spots. For the attacker, it is the map of what the defender
> looks for — hence of what must be camouflaged. Detailed in appendix [[../appendices/mitre-attack]].

---

## 6. Disobey (defensive side — reversing the reasoning)

The rubric flips: here, "disobey" means **not believing the naive defender's reassuring
assumptions**, and thinking like the attacker to better counter them.

- **You are told "the antivirus protects the endpoint".** It catches the known. An attacker
  obfuscates, runs in memory, lives off legitimate binaries (chapter 05). The mature defender adds
  **behavioural EDR** — because a signature alone is a wall with a known door.
- **You are told "no alert, so all is well".** The absence of an alert may mean the absence of a
  **sensor**, not the absence of an intrusion. "We see nothing" is reassuring only if you look in the
  right place. Threat hunting starts from precisely the opposite assumption: **assume** compromise
  and look for it.
- **You are told "this traffic is normal".** The malicious hides in the normal (beaconing in HTTPS,
  exfiltration in DNS). The defender suspects too-perfect regularity and abnormal volume, not only
  signatures.
- **You are told "the firewall blocks intrusions".** It blocks the **entrance**. But the attacker
  gets in via an **outbound** reverse shell (chapter 10) and moves **internally**. Perimeter defence
  alone is a hard shell around a soft core — hence **defence in depth** (chapter 30).

> **Principle.** Defensive security is not the art of preventing — it is the art of **seeing**. You
> cannot close every door (the attacker needs only one), so you instrument everything, reduce the
> noise, and train the eye to tell signal from noise. The best defender **thinks like the attacker**:
> they know what trace each technique leaves, hence where to place their sensors. That is why this
> grimoire teaches attack **and** defence: they are two readings of the same terrain.

---

## Key takeaways

1. **Blue team = detect, analyse, respond**; the asymmetry: the attacker needs one flaw, the defender
   must hold them all.
2. **The SOC** triages (Tier 1), investigates (Tier 2), hunts (Tier 3); **triage** is the real
   battlefield (noise vs signal).
3. **Sensors**: SIEM (logs), IDS (network), EDR (endpoint behaviour), AV (known files).
4. **Behavioural EDR** > signatures: it sees suspicious **chains** (hence offensive LOTL).
5. **Detection**: signatures (known), anomaly (unknown, noisy), behaviour (chains).
6. **MITRE ATT&CK**: the common language linking each offensive technique to its detection.
7. Defence is **seeing**, not only preventing — hence instrumentation and threat hunting.

---

## See also

- [[23-defensive-forensics]] — investigating after the incident
- [[24-defensive-incident-response]] — the response cycle
- [[25-logs-and-siem]] — the SOC's central sensor
- [[26-defensive-firewall-ids]] — the network sensor (Snort)
- [[30-security-principles]] — defence in depth, least privilege
- [[../appendices/mitre-attack]] — the ATT&CK matrix in detail
- Room notes: [[../rooms/defensive-security-intro]], [[../rooms/soc-fundamentals]]
