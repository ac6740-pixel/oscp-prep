---
title: "Networking — Nmap: Discovery and Scanning"
theme: "Networking"
level: "Intermediate"
language: en
related_rooms:
  - "Nmap: The Basics"
tags: [networking, nmap, scanning, ports, discovery, nse, enumeration, reconnaissance]
updated: 2026-09-20
---

# Networking — Nmap: Discovery and Scanning

> **In one sentence.** Before attacking, you must **know what exists**: which machines are
> online, which ports they open, which services and versions listen behind them. **Nmap**
> (*Network Mapper*) answers those questions — the first step of almost every offensive
> engagement, and the move every defender must learn to detect.

**Guiding analogy.** Nmap is a professional burglar's reconnaissance before the job: they
walk the building (host discovery), note every door and window (ports), test which are open
or locked (port states), and read the plates on the locks to learn the make and model
(version detection — hence the known flaws). You never force a door before you have scouted
it.

---

## 1. The three-step logic

Every use of Nmap follows the same progression:

```
1. HOST DISCOVERY    Who is online on the network?          (layer 3)
2. PORT SCANNING     Which ports are open on those hosts?   (layer 4)
3. DETECTION         Which service, version, OS?             (layer 7)
```

Each step refines the previous one: you discover live hosts, then scan *their* ports, then
identify *those* services. You do not blindly scan 65,535 ports on 254 machines — you
target.

---

## 2. Host discovery — who is online

```bash
nmap -sn 192.168.1.0/24          # PING SCAN: who replies on the subnet (no ports)
nmap -sn 10.10.10.1-50           # an IP range
nmap -Pn 10.10.10.5              # DON'T ping: treat the host as alive regardless
```

| Option | Role |
|---|---|
| `-sn` | Discovery only (ping scan), no port scan |
| `-Pn` | Skip discovery: assume the host is up and scan anyway |
| `-PR` | ARP discovery (local network, the most reliable and fast) |

> **Think like an operator — `-Pn`, disobeying the firewall.** Many hosts are configured
> **not to reply to ping** (ICMP blocked). Nmap then believes them "offline" and does not
> scan them. `-Pn` tells Nmap: "ignore the silence, scan anyway". You do not trust the
> absence of a reply — a silent host is often a protected one, hence interesting. On a local
> network, `-PR` (ARP) is unbeatable: ARP works even when ICMP is blocked (chapter 06).

---

## 3. Port scanning — which doors are open

```bash
nmap 10.10.10.5                  # default scan: the 1000 most common TCP ports
nmap -p 80,443,22 10.10.10.5     # specific ports
nmap -p 1-1000 10.10.10.5        # a range
nmap -p- 10.10.10.5              # ALL 65535 ports (slow but exhaustive)
nmap -F 10.10.10.5               # fast: the 100 most common ports
nmap --top-ports 20 10.10.10.5   # the 20 most frequent ports
```

### The scan types

```bash
nmap -sS 10.10.10.5              # SYN scan (half-open): fast, stealthy — DEFAULT as root
nmap -sT 10.10.10.5              # Connect scan: full handshake — without root, noisier
nmap -sU 10.10.10.5              # UDP scan: slow but reveals DNS, SNMP, DHCP…
```

> **The SYN scan (`-sS`) and the handshake.** Recall from chapter 06: Nmap sends a **SYN**,
> reads the reply, and **never completes** the handshake (it sends an RST instead of the
> final ACK). Result: SYN-ACK = **open port**, RST = **closed port**, no reply = **filtered**
> (firewall). It is stealthy because no full connection is established or logged by the
> application. `-sT` (connect) completes the handshake: noisier, but the only one possible
> without root rights.

### Port states — the nuance that matters

| State | Meaning |
|---|---|
| **open** | A service is actively listening — a target |
| **closed** | The port replies but no service listens |
| **filtered** | **No reply**: a firewall blocks — the port may hide a service |

> **`closed` ≠ `filtered` — disobey appearances.** A `filtered` port is not "nothing": it is
> a service **deliberately protected** by a firewall, hence often something worth hiding. The
> difference between the two is intelligence in itself: `closed` says "no service",
> `filtered` says "service + protection".

---

## 4. Version and OS detection — reading the plates

```bash
nmap -sV 10.10.10.5              # service VERSION (Apache 2.4.41, OpenSSH 8.2…)
nmap -O 10.10.10.5              # guess the operating system
nmap -A 10.10.10.5             # AGGRESSIVE: -sV + -O + scripts + traceroute
```

> **Think like an operator — the version *is* the vulnerability.** `-sV` is the most valuable
> option: knowing **`OpenSSH 7.2`** or **`vsftpd 2.3.4`** means you can immediately look up
> the associated CVEs (`searchsploit`, the Exploit-DB database). An up-to-date service is a
> dead end; an obsolete service is a door. Version detection turns a list of ports into a
> **list of potential exploits**. `vsftpd 2.3.4`, for instance, is infamous for its built-in
> backdoor.

---

## 5. NSE — the scripts, the real power

The **NSE** (*Nmap Scripting Engine*) turns Nmap from a scanner into a platform for
enumeration and light exploitation. Hundreds of ready-made scripts.

```bash
nmap -sC 10.10.10.5                          # default scripts (safe and useful)
nmap --script vuln 10.10.10.5                # look for known vulnerabilities
nmap --script smb-enum-shares 10.10.10.5     # enumerate SMB shares
nmap --script http-enum 10.10.10.5           # discover web directories
nmap --script ftp-anon 10.10.10.5            # test anonymous FTP access
nmap -p 445 --script smb-vuln-ms17-010 10.10.10.5  # test for EternalBlue!
```

Scripts are grouped by category: `default`, `safe`, `vuln`, `exploit`, `brute`, `discovery`,
`auth`. `--script vuln` alone spots many classic flaws.

---

## 6. Timing, output and stealth

```bash
# --- Speed (T0 = paranoid/slow … T5 = insane/loud) ---
nmap -T4 10.10.10.5              # fast, a good default on a stable network
nmap -T2 10.10.10.5              # slow, stealthy (against IDS)

# --- Output (keep an actionable record) ---
nmap -oN scan.txt 10.10.10.5     # normal text
nmap -oG scan.grep 10.10.10.5    # greppable format (for scripts)
nmap -oX scan.xml 10.10.10.5     # XML (for other tools)
nmap -oA scan 10.10.10.5         # all three formats at once

# --- Evasion (against firewall / IDS) ---
nmap -f 10.10.10.5              # fragment the packets
nmap -D RND:10 10.10.10.5      # decoys: drown your real IP among 10 fake ones
nmap --source-port 53 10.10.10.5  # pose as DNS traffic
nmap -sS -T2 -f 10.10.10.5     # a stealthy combination
```

> **Think like an operator — the speed/stealth trade-off.** `-T4` is fast but **screams** in
> an IDS's logs. `-T2`/`-T1` crawls but often slips under the radar. Decoys (`-D`) and source-
> port spoofing (`--source-port 53`) exploit the firewall's trust in certain "legitimate"
> ports (chapter 06). Always **save the output** (`-oA`): a full `-p-` scan takes time, you
> do not redo it — and the record feeds the report.

> **On defence.** An Nmap scan leaves a clear signature: a single IP hitting hundreds of
> ports in seconds. That is exactly what Snort/IDS detect (chapter
> [[26-defensive-firewall-ids]]): a spike of SYNs toward many ports = a scan in progress.
> Hence the offensive interest in slowing down (`-T2`) and fragmenting.

---

## 7. The typical enumeration command

The template a pentester runs to open on a target:

```bash
# 1. Fast: quickly identify open ports across the WHOLE range
nmap -p- --min-rate 1000 -T4 10.10.10.5 -oN ports.txt

# 2. Deep: versions + scripts ONLY on the ports found open
nmap -p 22,80,445 -sC -sV -A 10.10.10.5 -oN detail.txt
```

> **The two-step method.** You do not run `-sC -sV -p-` in one block (endless). You first
> **discover** all open ports (a light scan over `-p-`), **then** bring the artillery
> (`-sV -sC -A`) only against those ports. Speed *and* depth. It is the direct translation of
> the three-step logic in §1.

---

## 8. Disobey

- **You are told "this host is offline" (no ping).** `-Pn` scans anyway. Silence is not
  absence — it is often protection, hence a target.
- **You are told "this port is filtered, nothing to see".** `filtered` marks a *protected*
  service, not a non-existent one. It is more interesting than a closed port, not less.
- **You are told "the firewall blocks scans".** Fragmentation (`-f`), decoys (`-D`), spoofed
  source port (`--source-port 53`), slowness (`-T1`): so many ways to slip under or through.
  The firewall applies rules; the rules have exceptions you inhabit.
- **You are told "you must be root to scan".** For the SYN scan (`-sS`), yes. Without root,
  `-sT` (connect scan) works — noisier, but it gets through. The privilege constraint changes
  the *technique*, not the goal.

> **Principle.** Nmap embodies a truth of security: **you only attack what you first
> mapped**. The quality of an engagement is decided in reconnaissance, not in the final
> exploit. A mediocre operator fires an exploit at random; a good operator scans methodically
> until the target reveals its weak link — the obsolete version, the forgotten port, the
> anonymous share. The patient scan beats the hasty exploit.

---

## Key takeaways

1. **Three steps**: host discovery (`-sn`) → port scan (`-p-`) → detection (`-sV -sC`).
2. **`-sS`** (SYN, stealthy, root) vs **`-sT`** (connect, no root, noisy).
3. **`open` / `closed` / `filtered`**: `filtered` = protected service, not absent.
4. **`-sV` turns ports into vulnerabilities** (version → CVE → exploit).
5. **NSE** (`-sC`, `--script vuln`): automated enumeration and flaw detection.
6. **`-Pn`** scans hosts that do not reply to ping.
7. **Two-step method**: `-p-` fast, then `-sV -sC` on the ports found.
8. **`-oA`**: always save; **`-T2`/`-f`/`-D`** for stealth against IDS.

---

## See also

- [[06-networking-models-protocols]] — ports, TCP handshake, layers (the basis of scanning)
- [[26-defensive-firewall-ids]] — how an IDS detects an Nmap scan
- [[27-defensive-vulnerability-scanners]] — Nessus/OpenVAS: the next level up
- [[20-web-enumeration]] — chaining into web enumeration of found services
- [[31-notable-exploits]] — EternalBlue (`smb-vuln-ms17-010`) found by NSE
- Room note: [[../rooms/nmap-the-basics]]
