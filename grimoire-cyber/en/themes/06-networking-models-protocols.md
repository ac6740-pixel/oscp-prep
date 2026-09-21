---
title: "Networking — Models, Protocols and Ports"
theme: "Networking"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Networking Essentials"
  - "Networking Core Protocols"
tags: [networking, osi, tcp-ip, ip, dhcp, arp, icmp, dns, http, ftp, smtp, ports, nat]
updated: 2026-09-20
---

# Networking — Models, Protocols and Ports

> **In one sentence.** Every remote attack travels over the network. Understanding *how* two
> machines talk — the layers a packet crosses, the protocols it carries, the ports it knocks
> on — is understanding the attack surface itself. An open port is a door; a cleartext
> protocol is a conversation you can listen to.

**Guiding analogy.** The network is a worldwide postal system. The **IP address** is the
building's address, the **port** is the flat number, the **protocol** is the language the
letter is written in. The **layers** (OSI) are the successive services that handle the mail:
the sender, the sorting office, the truck, the road, the postman. At every level, you can
intercept, read or forge.

---

## 1. The two layered models

A message does not leap from one machine to another: it **descends** a stack of layers at
the sender (each layer wraps it), crosses the network, then **climbs** the stack at the
receiver (each layer unwraps it). Two models describe this stacking.

| # | OSI (theoretical, 7 layers) | TCP/IP (real, 4 layers) | Example | Unit |
|---|---|---|---|---|
| 7 | Application | Application | HTTP, DNS, FTP | Data |
| 6 | Presentation | Application | TLS, encryption | Data |
| 5 | Session | Application | Sessions | Data |
| 4 | Transport | Transport | **TCP, UDP** | Segment |
| 3 | Network | Internet | **IP, ICMP** | Packet |
| 2 | Data Link | Network Access | **Ethernet, ARP, MAC** | Frame |
| 1 | Physical | Network Access | Cable, Wi-Fi | Bits |

> **The operator's reflex: think in layers.** An attack always targets a specific layer.
> *ARP spoofing* → layer 2. *IP spoofing* → layer 3. *Port scan / SYN flood* → layer 4. *SQL
> injection / XSS* → layer 7. Knowing which layer you operate at is knowing which tool to
> reach for and which defence you face. "Which layer is the problem at?" is the first
> question of any diagnosis — offensive or defensive.

---

## 2. Addressing: IP, MAC, subnets

**The IP address** identifies a machine on a network (layer 3). Two versions coexist:

- **IPv4**: `192.168.1.10` — four octets, ~4 billion addresses (exhausted).
- **IPv6**: `2001:db8::1` — 128 bits, a near-infinite space.

**The MAC address** identifies a **network card** physically (layer 2):
`00:0C:29:AB:CD:EF`. It is supposed to be unique and burned in — but **forgeable** in one
command (`macchanger`, `ip link set ... address`). Another constraint you disobey.

**Private vs public addresses.** Some ranges are reserved for internal networks and not
routable on the Internet:

| Private range | Use |
|---|---|
| `10.0.0.0/8` | Large enterprise networks |
| `172.16.0.0/12` | Medium networks |
| `192.168.0.0/16` | Home and small-office networks |

**CIDR** (`/24`) says how many bits define the network. `192.168.1.0/24` = addresses from
`192.168.1.1` to `192.168.1.254` (254 hosts). A pentester reads a `/24` as "254 potential
targets to scan".

---

## 3. Transport: TCP vs UDP

Layer 4 offers two transports, opposite by choice:

| | TCP | UDP |
|---|---|---|
| Reliability | **Guaranteed** (acknowledgements, retransmission) | **None** (send and forget) |
| Order | Preserved | Not guaranteed |
| Speed | Slower | Fast |
| Connection | Established (*handshake*) | Connectionless |
| Use | Web, mail, SSH, file transfer | DNS, DHCP, VoIP, streaming |

**The TCP *three-way handshake*** — the three-step handshake that opens every TCP
connection:

```
Client                    Server
  │──────── SYN ─────────▶│   "I want to talk" (synchronise)
  │◀────── SYN-ACK ───────│   "OK, so do I"
  │──────── ACK ─────────▶│   "Perfect, let's go"
  │                       │
  │═════ connection established ═══│
```

> **Think like an operator — the handshake is the basis of port scanning.** Nmap
> manipulates exactly this handshake to discover open ports (see [[09-networking-nmap]]). A
> **SYN scan** sends the SYN, observes the reply (SYN-ACK = open, RST = closed) and **never
> completes** the handshake — stealthy, since no full connection is logged. A **SYN flood**
> sends thousands of SYNs without ever replying, saturating the server's connection table:
> that is a denial of service (layer 4). Understanding the three arrows is understanding half
> of network attacks.

---

## 4. The service protocols (layer 2/3)

These protocols make the local network itself work:

| Protocol | Role | Analogy |
|---|---|---|
| **DHCP** | Automatically assigns an IP to an arriving machine | The caretaker giving a flat number to the newcomer |
| **ARP** | Translates an IP (layer 3) to a MAC (layer 2) on the local network | The directory linking "flat 10" to the name on the mailbox |
| **ICMP** | Control and diagnostic messages (`ping`, `traceroute`) | The "undeliverable parcel" notices, route probing |
| **NAT** | Translates private IPs to one shared public IP | A company switchboard (one number for a hundred desks) |

> **Think like an operator — ARP poisoning.** ARP is **naive by design**: a machine takes
> at its word whoever replies "I'm the one with that IP". An attacker on the local network
> sends fake ARP replies to impersonate the gateway: all the victims' traffic then flows
> **through them** (*Man-in-the-Middle*). They can read, modify, inject. No software flaw —
> just a protocol that trusts without verifying. It is the textbook case of chapter
> [[08-networking-traffic-analysis]].

> **ICMP and reconnaissance.** `ping` (ICMP echo) says whether a host is online;
> `traceroute` reveals the network path, machine by machine. But ICMP also serves as a
> stealthy **exfiltration** channel (*ICMP tunneling*): you hide data in the data field of
> ping packets, which few firewalls inspect.

---

## 5. The application protocols (layer 7) and their ports

This is where the services you attack live. A **port** identifies the targeted service on a
machine. Knowing them by heart means reading a scan result at a glance.

| Port | Protocol | Role | Cleartext? |
|---|---|---|---|
| **20/21** | FTP | File transfer | **Yes** — sniffable credentials |
| **22** | SSH | Secure remote shell | No (encrypted) |
| **23** | Telnet | Remote shell | **Yes** — all cleartext, to be banned |
| **25** | SMTP | Sending email | **Yes** (historically) |
| **53** | DNS | Name resolution | **Yes** — tunneling, exfiltration |
| **67/68** | DHCP | IP assignment | — |
| **80** | HTTP | Web | **Yes** — everything readable |
| **110** | POP3 | Receiving email | **Yes** |
| **143** | IMAP | Synchronising email | **Yes** |
| **443** | HTTPS | Encrypted web | No (TLS) |
| **445** | SMB | Windows file sharing | — (**EternalBlue**, lateral movement) |
| **3389** | RDP | Windows remote desktop | No (encrypted) — brute force |

### 5.1 DNS — the directory of the Internet

**DNS** translates `example.com` into `93.184.216.34`. Without it, you would have to
memorise IPs.

```bash
nslookup example.com          # simple resolution
dig example.com               # more detailed (Linux)
dig example.com MX            # the domain's mail servers
dig example.com ANY           # all records
whois example.com             # domain owner, dates, contacts
```

Key record types: **A** (name → IPv4), **AAAA** (→ IPv6), **MX** (mail servers), **NS**
(name servers), **CNAME** (alias), **TXT** (free text, often SPF/DKIM).

> **Think like an operator — DNS, a recon goldmine and exfiltration channel.** In recon, DNS
> reveals a target's infrastructure: subdomains (`mail.`, `vpn.`, `dev.`), mail servers, IP
> ranges. A misconfigured **zone transfer** (`dig AXFR`) sometimes hands over the *entire*
> DNS map at once. And since DNS leaves almost every network (firewalls let it through), it
> is the favourite **exfiltration** channel: you encode stolen data into subdomain queries
> (`stolendata.attacker.com`) that the attacker's DNS server collects. WHOIS, for its part,
> gives names, emails and dates — raw material for targeted *phishing*.

### 5.2 The mail protocols

| Protocol | Role |
|---|---|
| **SMTP** (25) | **Send** an email (client to server, and between servers) |
| **POP3** (110) | **Download** your email (then often delete it from the server) |
| **IMAP** (143) | **Synchronise** your email (stays on the server, multi-device) |

> **POP3 vs IMAP.** POP3 *fetches and deletes* (single device, offline). IMAP *synchronises
> and keeps* (multiple devices, the server is authoritative). Today IMAP dominates. In
> cleartext, these three protocols expose credentials and mail content to anyone listening —
> hence their encrypted versions (see [[07-networking-secure-protocols]]).

---

## 6. Think like an operator — the network as attack surface

This whole chapter boils down to one offensive reading grid:

| Network element | What the operator does with it |
|---|---|
| An **open port** | A door: every listening service is a potential target |
| A **cleartext protocol** (FTP, HTTP, Telnet, POP3) | A conversation to sniff: credentials, data, sessions |
| **ARP** | Place yourself as Man-in-the-Middle on the local network |
| **DNS** | Map the target, then exfiltrate over a tolerated channel |
| **NAT / private IP** | Once *inside* the network, all internals become reachable |
| **ICMP** | Discover live hosts, tunnel data |
| The **TCP handshake** | Scan stealthily, or saturate (DoS) |

> **The through-line.** The network was designed in the 70s-80s to **work**, not to
> **resist**. A huge share of the founding protocols (ARP, DNS, HTTP, SMTP, Telnet) **trusts
> without verifying** and **speaks in cleartext**. Security was bolted on top (the "S" of
> HTTPS, SSH, etc. — chapter 07). The operator exploits precisely this native trust layer
> nobody ever removed.

---

## 7. Disobey

- **You are told "this MAC address is unique and burned in".** `macchanger -r eth0` changes
  it in a second. The "immutable" hardware identity is just an editable field — useful for
  bypassing MAC filtering or muddying the trail.
- **You are told "this service only listens internally".** A private IP is unreachable only
  *from outside*. Once you have a foothold in the network (or a *pivot*), all internals are
  within reach. The inside/outside boundary is a firewall, not a law of physics.
- **You are told "the firewall blocks everything".** It blocks what it was told to block.
  DNS (53) and often HTTP/HTTPS (80/443) almost always leave — you smuggle shells and
  exfiltration *inside* these allowed protocols (*tunneling*).
- **You are told "this port is closed".** Closed today says nothing about *filtered*: a
  filtered port (no reply) often hides a firewall-protected service, not an absent one. The
  difference between `closed` and `filtered` (Nmap) is information in itself.

> **Principle.** Every network protocol embodies a trade-off between working and protecting
> itself, decided in an era when the threat was theoretical. The operator knows each
> protocol's history: what it verifies, what it takes on trust, what it encrypts, what it
> leaves in cleartext. The flaw is almost always in what the protocol chose **not** to do.

---

## Key takeaways

1. **Think in layers**: each attack targets one (ARP=2, IP=3, scan=4, web=7).
2. **TCP reliable (handshake), UDP fast without guarantees.** The SYN/SYN-ACK/ACK handshake
   is the basis of port scanning.
3. **Ports by heart**: 21 FTP, 22 SSH, 25 SMTP, 53 DNS, 80 HTTP, 443 HTTPS, 445 SMB, 3389
   RDP.
4. **Cleartext protocols = eavesdropping**: FTP, HTTP, Telnet, POP3/IMAP/SMTP expose
   everything.
5. **ARP trusts without verifying** → Man-in-the-Middle on the LAN.
6. **DNS** maps the target and serves as a tolerated exfiltration channel.
7. Network security was **bolted on afterwards**: the native trust of old protocols is the
   attack surface.

---

## See also

- [[07-networking-secure-protocols]] — TLS, SSH, VPN: the security added on top
- [[08-networking-traffic-analysis]] — capturing and reading this traffic (Wireshark, tcpdump)
- [[09-networking-nmap]] — discovering hosts, ports and services
- [[31-notable-exploits]] — EternalBlue (SMB/445) and others
- Room notes: [[../rooms/networking-essentials]], [[../rooms/networking-core-protocols]]
