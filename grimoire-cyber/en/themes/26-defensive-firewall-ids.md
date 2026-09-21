---
title: "Defence — Firewalls and IDS (Snort)"
theme: "Defence / Blue Team"
level: "Intermediate → Advanced"
language: en
related_rooms:
  - "Firewall Fundamentals"
  - "IDS Fundamentals"
  - "Snort Challenge - The Basics"
tags: [defence, firewall, ids, ips, snort, rules, signature, detection, network]
updated: 2026-09-20
---

# Defence — Firewalls and IDS (Snort)

> **In one sentence.** The **firewall** decides *who* may pass on the network; the **IDS/IPS** watches
> *what* passes and alerts (or blocks) on the suspicious. Together they form the network's guard post —
> and **Snort** is the reference open-source tool for writing the rules that decide what is suspicious.
> It is the direct defensive counterpart of traffic analysis (chapter 08).

**Guiding analogy.** The **firewall** is the bouncer at the door: it checks a **list** (this IP, this
port, yes or no) but does not read the contents of the bags. The **IDS** is the **X-ray scanner**: it
inspects *what the packets contain* and recognises the shape of a weapon (an attack signature). The
first filters on identity; the second on content.

---

## 1. The firewall — filtering who passes

A **firewall** controls network traffic by **rules**: allow or block based on source/destination IP,
port, protocol (chapter 06's notions).

| Type | What it examines | Level |
|---|---|---|
| **Packet filtering** (*stateless*) | Each packet in isolation (IP, port) | Basic, fast |
| **Stateful** | The connection context (is it part of an established exchange?) | Standard |
| **Application / NGFW** | The application content (layer 7), identity, reputation | Advanced |

> **Think like an operator — what the firewall does not see.** A classic firewall filters by **port
> and IP**, not by intent. Hence all the grimoire's evasions: the **outbound** reverse shell on port
> 443 (chapter 10) looks like legitimate web; the DNS tunnel (chapter 06) goes through an always-open
> port; SSH pivoting (chapter 07) encrypts everything. The firewall says "this port is allowed" — it
> does not know *what* travels inside. That is precisely the IDS's job.

---

## 2. IDS vs IPS — detect or block

| | **IDS** (Detection) | **IPS** (Prevention) |
|---|---|---|
| Action | **Alerts** (observes and reports) | **Blocks** (acts) |
| Position | Out-of-band (a copy of the traffic) | Inline (on the path) |
| Risk | Stops nothing | A false positive blocks legitimate traffic |
| Analogy | A camera alerting the guard | An armoured door that locks itself |

Two detection methods (as in chapter 22):

- **Signature-based**: recognise a **known** attack pattern (precise, blind to the new).
- **Anomaly-based**: spot the deviation from normal (detects the unknown, more false positives).

---

## 3. Snort — writing your own rules

**Snort** is the reference open-source IDS/IPS. It inspects traffic (live or from a `.pcap`, chapter
08) and raises an alert when a packet matches a **rule**.

**Anatomy of a Snort rule:**

```
alert tcp any any -> any 80 (msg:"HTTP detected"; content:"GET"; sid:1000001; rev:1;)
└─┬─┘ └┬┘ └┬┘ └┬┘ └┬┘└┬┘ └────────────────── options ──────────────────────┘
 action │  IP  │  dir │ dst port
     protocol src port
```

**The header** (mandatory, in order):

| Field | Values |
|---|---|
| **action** | `alert`, `log`, `pass`, `drop`, `reject` |
| **protocol** | `tcp`, `udp`, `icmp`, `ip` |
| **IP / port** | `any`, `192.168.1.0/24`, `80`, `[80,443]`, `!22` |
| **direction** | `->` (one-way) or `<>` (two-way) |

> **Two syntax traps to remember.** `<-` **does not exist**: for "B to A", write `B -> A`. And even
> ICMP, which has no ports, requires `any` in their place (`alert icmp any any -> any any`), or Snort
> no longer knows where each field begins.

**The most useful options:**

```
msg:"Description";          # the alert label — always include one
content:"GET";              # pattern to look for (CASE-SENSITIVE)
content:"|47 45 54|";       # hexadecimal equivalent (pipes)
nocase;                     # makes the preceding content case-insensitive
sid:1000001;                # unique identifier (≥ 1,000,000 for custom rules) — MANDATORY
rev:1;                      # revision number
flow:established,to_server; # session state (avoids false positives on scans)
dsize:>100;                 # payload size
reference:cve,2017-0144;    # traceability to a CVE
```

> **Think like an operator — a rule detects what you can describe.** Writing a Snort rule forces you to
> **know the attack's signature precisely**: which byte, at which position, in which direction. To
> detect Log4Shell (chapter 31), you must know the payload contains `${jndi:`; for EternalBlue, know the
> characteristic SMB pattern. It is chapter 22 in action: **you only detect what you understand.** And
> conversely, the attacker who knows the rules tries to **vary their payload** (encoding, case,
> fragmentation) to match no signature — hence PCRE rules, more flexible than plain `content`.

---

## 4. Running Snort and reading the output

```bash
# Analyse a pcap with a rules file (without preprocessors)
sudo snort -c local.rules -r capture.pcap -A console

# With the full configuration (preprocessors — required for the http_* modifiers)
sudo snort -c /etc/snort/snort.conf -r capture.pcap -A console

# Validate a rules file's syntax without analysing traffic
sudo snort -c local.rules -T

# Count the distinct rules triggered
sudo snort -c local.rules -r capture.pcap -A console 2>&1 \
  | grep -oE '\[1:[0-9]+:[0-9]+\]' | sort -u | wc -l
```

> **Do not confuse alerts and rules.** The number of **alerts** (total events) differs from the number
> of distinct **rules** triggered (unique SIDs). "5 goals, 2 scorers": fifty alerts can come from one
> noisy rule. You count distinct SIDs (`sort -u`) to know *which* rules matched, and occurrences
> (`uniq -c`) to spot the noisiest.

> **The "0 alerts without error" trap.** If Snort starts without error but raises no alert, it is a
> **logic error**, not a syntax one: the rule does not match the real traffic. You then inspect the pcap
> (`tcpdump -A`, chapter 08) to compare what the rule looks for against what actually passes. Classic
> error: `content:"|67 65 74|"` looks for `get` in lowercase, absent from real HTTP traffic (uppercase
> methods) — fix with `"GET"` or add `nocase`.

---

## 5. Disobey (both sides)

- **You are told "the firewall blocks intrusions".** It filters the **entrance** by port/IP. An
  outbound reverse shell on 443 (chapter 10), a DNS tunnel (chapter 06) cross it: they use allowed
  channels. The firewall sees the port, not the intent.
- **You are told "the IDS spots attacks".** It spots **known** attacks (signatures). Varying the payload
  — encoding, case, fragmentation (Nmap's `-f`, chapter 09) — makes it escape the signature. Hence
  anomaly and behaviour detection, harder to bypass.
- **You are told (defensive side) "my rule raises nothing, it's broken".** Check the **logic** before
  the syntax: compare the rule to the pcap's real traffic. "0 alerts" is almost always a mismatch, not
  a bug.
- **You are told "the IPS blocks everything suspicious".** An over-aggressive IPS blocks **legitimate**
  traffic (false positives) — a denial of service you can sometimes **trigger** by spoofing a trusted
  IP to get it banned. Automatic prevention has its own blind spots.

> **Principle.** The firewall and the IDS embody two trusts: one trusts **identity rules** (this port,
> this IP), the other a **catalogue of signatures** (this shape = this attack). The offensive operator
> attacks both assumptions: go through an allowed channel (the firewall does not look inside), vary the
> payload (no signature matches). The defensive operator knows this, and so layers up — filtering **and**
> signatures **and** anomaly **and** behaviour. A guard post's security never rests on a single type of
> control: it is **defence in depth** (chapter 30) applied to the network.

---

## Key takeaways

1. **Firewall = who passes** (IP/port); **IDS/IPS = what passes** (content/signature).
2. A classic firewall **does not look inside**: reverse shell on 443, DNS tunnel cross it.
3. **IDS alerts, IPS blocks**; detection by **signature** (known) or **anomaly** (unknown).
4. **Snort rule**: `action proto IP port -> IP port (options; sid; rev;)` — `<-` does not exist, ICMP
   still requires `any` for the port.
5. **Key options**: `content`/`nocase`, `sid` (≥ 1,000,000), `flow`, `reference:cve`.
6. **Alerts ≠ rules**: count distinct SIDs (`sort -u`), not events.
7. **0 alerts without error = logic error**: compare the rule to the real pcap.

---

## See also

- [[08-networking-traffic-analysis]] — the traffic Snort inspects (tcpdump/Wireshark)
- [[06-networking-models-protocols]] — ports, protocols, the basis of rules
- [[09-networking-nmap]] — the scan the IDS detects (and `-f`/`-T2` evasion)
- [[22-defensive-soc]] — the IDS as a SOC sensor
- [[31-notable-exploits]] — writing rules for EternalBlue, Log4Shell
- [[../appendices/snort-cheatsheet]] — the full Snort cheat sheet
- Room notes: [[../rooms/firewall-fundamentals]], [[../rooms/ids-fundamentals]], [[../rooms/snort-challenge]]
