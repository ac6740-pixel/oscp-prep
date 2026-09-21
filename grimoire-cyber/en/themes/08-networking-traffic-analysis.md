---
title: "Networking — Traffic Analysis (Wireshark, tcpdump, tshark)"
theme: "Networking"
level: "Intermediate"
language: en
related_rooms:
  - "Wireshark: The Basics"
  - "Tcpdump: The Basics"
  - "TShark Challenge I: Teamwork"
tags: [networking, pcap, wireshark, tcpdump, tshark, sniffing, ioc, forensics, filters]
updated: 2026-09-20
---

# Networking — Traffic Analysis (Wireshark, tcpdump, tshark)

> **In one sentence.** Capturing and reading network traffic is **listening to the
> machines' conversation**. On the offensive side, you harvest cleartext credentials and map
> a target; on the defensive side, you reconstruct an intrusion packet by packet. The same
> capture file (`.pcap`) serves attacker and analyst — only the intent differs.

**Guiding analogy.** A network capture is a **recording of every communication** passing
through a point. Wireshark is the listening desk with full transcription and highlighting;
tcpdump is the discreet microphone you place and retrieve; tshark is the same microphone,
but scriptable to process thousands of hours of recording automatically.

---

## 1. Three tools, one material

They all handle **packets**, often stored in a **`.pcap`** (*packet capture*) file.

| Tool | Interface | Strength | When to use |
|---|---|---|---|
| **Wireshark** | Graphical | Visual analysis, dissection, stream following | Fine investigation, learning |
| **tcpdump** | Command line | Lightweight, everywhere, fast capture | On a server, a target, no GUI |
| **tshark** | Command line | Scriptable Wireshark | Automate, process in bulk |

> **The field reflex.** You often **capture** with tcpdump (lightweight, present on almost
> every Linux machine) and **analyse** with Wireshark (on your own machine, visual comfort).
> tshark fills the middle when you must automate without an interface.

---

## 2. tcpdump — capturing on the command line

```bash
# --- Capture ---
sudo tcpdump -i eth0                     # listen on interface eth0
sudo tcpdump -i eth0 -w capture.pcap     # write to a file (-w)
sudo tcpdump -i eth0 -c 100              # stop after 100 packets
sudo tcpdump -i any                      # all interfaces

# --- Reading a file ---
tcpdump -r capture.pcap                  # replay a pcap
tcpdump -r capture.pcap -n               # NO DNS resolution (faster, more readable)
tcpdump -r capture.pcap -A -n            # payload in ASCII (read HTTP)
tcpdump -r capture.pcap -X -n            # hex + ASCII side by side
tcpdump -r capture.pcap -v -n            # verbose (TTL, IP ID, flags…)
tcpdump -r capture.pcap -e               # Ethernet headers (MAC addresses)
```

Most useful options:

| Option | Effect |
|---|---|
| `-i <interface>` | Listening interface (`-i any` = all) |
| `-r <file>` | Read a pcap instead of listening |
| `-w <file>` | Write the capture to a pcap |
| `-n` | No DNS/port resolution (faster, clearer) |
| `-A` | Show the payload in ASCII |
| `-X` | Payload in hex **and** ASCII |
| `-v` / `-vv` | Verbose (TTL, IP ID, flags) |
| `-c N` | Stop after N packets |
| `-e` | Show link-layer headers (MAC) |

### BPF filters (at capture)

**BPF** filters select packets *at capture time* — a syntax shared with Wireshark on the
capture side:

```bash
tcpdump -r capture.pcap host 192.168.1.1          # traffic to/from an IP
tcpdump -r capture.pcap src host 10.0.0.5         # source only
tcpdump -r capture.pcap dst host 10.0.0.5         # destination only
tcpdump -r capture.pcap port 445                  # a specific port
tcpdump -r capture.pcap portrange 8000-8100       # a range
tcpdump -r capture.pcap tcp                        # a protocol
tcpdump -r capture.pcap 'tcp port 80 and host 10.0.0.1'   # combination
tcpdump -r capture.pcap 'tcp[tcpflags] & tcp-syn != 0'    # SYN packets
tcpdump -r capture.pcap net 192.168.1.0/24        # a subnet
```

---

## 3. Wireshark — visual analysis

Wireshark opens a `.pcap` and dissects it in three panes: the packet **list**, the **detail**
by layers (Ethernet → IP → TCP → HTTP), and the raw **bytes**.

### Display filters (≠ capture filters!)

**Crucial distinction**: **capture** filters (BPF, `host 1.1.1.1`) decide what you *record*;
**display** filters (Wireshark syntax, `ip.addr == 1.1.1.1`) decide what you *show* from an
already-made capture. Confusing the two syntaxes is the beginner's error.

```
ip.addr == 10.10.10.5              # any packet with this IP (source OR dest)
ip.src == 10.10.10.5               # specific source
tcp.port == 443                    # a port
http                               # only the HTTP protocol
http.request.method == "POST"      # POST requests (often credentials)
dns                                # DNS queries
tcp.flags.syn == 1 && tcp.flags.ack == 0   # SYNs (connection starts → scans)
frame contains "password"          # any packet containing the word "password"
tcp.stream eq 3                    # isolate a whole TCP conversation
```

### Follow a stream (*Follow Stream*)

The king feature: right-click a packet → **Follow → TCP Stream** reconstructs the **whole
conversation** between two machines, in order, readable. On cleartext HTTP or FTP, you read
credentials, requests and responses directly.

> **Think like an operator — the credential harvest.** On a capture containing **cleartext**
> traffic, a few filters harvest secrets:
> - `http.request.method == "POST"` → login forms (credentials in the body).
> - `ftp` → the `USER` and `PASS` commands appear in full.
> - `telnet` → the whole session, keystroke by keystroke.
> - *Follow TCP Stream* on any of them → the complete conversation.
>
> It is the living demonstration of chapter 06: a cleartext protocol is a conversation
> offered to whoever listens. It is also why the attacker ARP-spoofs (chapter 06) first, to
> make the victims' traffic **flow** through their machine.

---

## 4. tshark — scriptable Wireshark

tshark brings Wireshark's power to the command line, hence **automatable**:

```bash
tshark -r capture.pcap                                   # read a pcap
tshark -r capture.pcap -Y "http.request.method==POST"    # DISPLAY filter (-Y)
tshark -r capture.pcap -Y "dns" -T fields -e dns.qry.name  # extract queried DNS names
tshark -r capture.pcap -q -z conv,tcp                    # statistics: TCP conversations
tshark -r capture.pcap -T fields -e ip.src -e ip.dst | sort | uniq -c | sort -rn
#   → top source/destination pairs (who talks most to whom)
```

> **Think like an operator — tshark for scale.** Faced with a multi-GB capture, the human
> eye gives up. tshark extracts in one line *every* queried DNS domain (useful to spot a C2
> domain or exfiltration), *every* User-Agent, *every* contacted IP. You then chain with
> chapter 01's tools (`sort | uniq -c | sort -rn`) to surface the anomaly: the domain
> contacted 4000 times, the IP that sent a single strange packet.

---

## 5. IOC extraction — from a capture to indicators

An **IOC** (*Indicator of Compromise*) is an actionable trace: IP, domain, hash, string.
Extracting them from a capture is the core of analysis.

```bash
# Readable HTTP headers
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -aE "^(GET|POST|Host|User-Agent)"

# User-Agents (identify the client/malware)
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -a "User-Agent:" | sort -u

# Contacted hosts
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -a "Host:" | sort -u

# Full URLs
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -oaE 'https?://[^ "]+' | sort -u

# Long Base64 strings (decode candidates — often payloads)
tcpdump -r capture.pcap -A -n 2>/dev/null | grep -oaE '[A-Za-z0-9+/]{40,}={0,2}' | sort -u
```

> **The typical defensive workflow.** *Detect* an alert (an IDS raised a flag) → *isolate*
> the matching capture → *read* the payload (`tcpdump -A`) → *extract* the IOCs
> (`grep -oaE`) → *decode* the payloads (`base64 -d`) → *contextualise* (IP ID, TTL, ports).
> It is the bridge between this chapter and [[26-defensive-firewall-ids]] (Snort) and
> [[28-malware-static-analysis]] (decoding the payload).

---

## 6. Disobey

- **You are told "it's encrypted, capturing is useless".** Even encrypted, a capture yields
  the **metadata** (who, when, how much), the **SNI** (which site), the **certificates**,
  and reveals a misconfigured TLS. Capture first, sort afterwards (see
  [[07-networking-secure-protocols]]).
- **You are told "this traffic is normal".** The "normal" is precisely what the malicious
  hides behind: a tunnel in DNS, exfiltration in HTTPS, a C2 mimicking a CDN. The defensive
  operator suspects too-perfect regularity (steady connections at fixed intervals = malware
  *beaconing*).
- **You are told "you must be root to capture".** Often true — but an account in the
  `wireshark` group, an interface already in monitor mode, or a capture already written by
  someone else in `/tmp` bypass the obstacle. The privilege constraint has edges.
- **You are told "the capture filter kept nothing".** Check you did not confuse the
  **capture** filter (BPF) with the **display** filter (Wireshark): an `ip.addr==` in BPF
  matches nothing, and neither does a `host` as a display filter. Half of "0 packets" comes
  from that.

> **Principle.** A network capture is **raw truth**: unlike logs you can erase (chapter 02),
> it records what *actually* happened on the wire. The attacker uses it to steal what passes
> in cleartext; the defender uses it to prove the intrusion the erased logs tried to hide.
> Whoever controls the capture point sees everything — hence the importance, on both sides,
> of knowing *where* to sit.

---

## Key takeaways

1. **Capture with tcpdump** (lightweight, everywhere), **analyse with Wireshark** (visual),
   **automate with tshark**.
2. **Capture filter (BPF, `host`) ≠ display filter (`ip.addr==`)**: do not confuse the
   syntaxes.
3. **`-n`** everywhere: no DNS resolution, faster and more readable.
4. **Follow TCP Stream** reconstructs a whole conversation — cleartext credentials included.
5. **Cleartext = harvest**: `http POST`, `ftp`, `telnet` yield the secrets.
6. **tshark + `sort | uniq -c`** surfaces the anomaly in massive captures.
7. A capture is **raw truth** that erased logs cannot contradict.

---

## See also

- [[06-networking-models-protocols]] — the protocols and layers you observe
- [[07-networking-secure-protocols]] — what encryption does (or does not) leak
- [[26-defensive-firewall-ids]] — Snort: rules that detect within this same traffic
- [[28-malware-static-analysis]] — decoding payloads extracted from a capture
- [[01-linux-command-line]] — `grep`/`sort`/`uniq` for sorting extractions
- Room notes: [[../rooms/wireshark-the-basics]], [[../rooms/tcpdump-the-basics]], [[../rooms/tshark-challenge-i]]
