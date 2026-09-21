---
title: "Appendix — Snort Cheat Sheet"
theme: "Appendix / Reference"
language: en
tags: [appendix, snort, ids, rules, syntax, troubleshooting]
updated: 2026-09-20
---

# Appendix — Snort Cheat Sheet

Quick reference for writing and troubleshooting Snort rules. Complements chapter
[[../themes/26-defensive-firewall-ids]].

---

## Rule structure

```
action protocol src_IP src_port -> dst_IP dst_port (option1:value; option2:value; sid:XXX; rev:1;)
└───────────────── HEADER ──────────────────────┘ └──────────── OPTIONS ──────────────────────────┘
```

**Golden rule**: a space between every field, and a space before the opening parenthesis. Each option
ends with `;`.

### Header

| Field | Values |
|---|---|
| action | `alert` `log` `pass` `drop` `reject` `sdrop` |
| protocol | `tcp` `udp` `icmp` `ip` |
| IP | `any` `192.168.1.1` `192.168.1.0/24` `!10.0.0.1` `[10.0.0.1,10.0.0.2]` |
| port | `any` `80` `[80,443]` `80:100` `:1024` `1024:` `!80` |
| direction | `->` (one-way) · `<>` (two-way) |

> `<-` **does not exist**. For "B to A", write `B -> A`. ICMP has no ports but still requires `any`
> in their place.

---

## Essential options

```
msg:"Readable description";    # label — always include one
sid:1000001;                   # unique identifier — MANDATORY (≥ 1,000,000 for custom rules)
rev:1;                         # revision number
content:"GET";                 # raw text (CASE-SENSITIVE)
content:"|47 45 54|";          # hexadecimal (pipes) — equivalent to "GET"
content:"get"; nocase;         # case-insensitive
content:"admin"; offset:10;    # start searching at byte 10
content:"admin"; depth:20;     # only search the first 20 bytes
content:!"ldap://";            # NEGATION — matches if absent
pcre:"/\$\{jndi\:/i";          # Perl regular expression
flow:established,to_server;    # session state (avoids false positives on scans)
dsize:>100;                    # payload size
flags:S;                       # TCP flags (S=SYN, A=ACK, F=FIN, R=RST, P=PSH, U=URG)
reference:cve,2017-0144;       # link to a CVE
```

**`sid` ranges**: 1–999,999 (official Talos), ≥ 1,000,000 (local rules), 2xxxxxxx (Emerging Threats).

**HTTP modifiers** (require the `http_inspect` preprocessor, so `-c snort.conf`): `http_method`,
`http_uri`, `http_header`, `http_cookie`, `http_client_body`, `http_stat_code`.

---

## Running

```bash
sudo snort -r capture.pcap -c local.rules -A console      # pcap + direct rules (no preproc.)
sudo snort -r capture.pcap -c /etc/snort/snort.conf -A console  # with preprocessors (http_*)
snort -r capture.pcap -c local.rules -A console -l .      # redirect the log directory
sudo snort -c local.rules -T                              # validate syntax only
```

### Output modes (`-A`)

| Mode | Destination | Use |
|---|---|---|
| `console` | Screen | Quick counting, immediate reading |
| `fast` | `/var/log/snort/alert` | Compact one-line format |
| `full` | `/var/log/snort/alert` | Detailed with headers |
| `cmg` | Screen | Console + hex dump |

### Counting triggered rules

```bash
sudo snort -c local.rules -r capture.pcap -A console 2>&1 \
  | grep -oE '\[1:[0-9]+:[0-9]+\]' | sort -u | wc -l      # number of distinct SIDs
sudo snort -c local.rules -r capture.pcap -A console 2>&1 \
  | grep -oE '\[1:[0-9]+:[0-9]+\]' | sort | uniq -c | sort -rn   # the noisiest
```

> **Alerts ≠ rules**: the total events differ from the number of distinct SIDs. "5 goals, 2 scorers."

---

## Troubleshooting

| Message / symptom | Cause | Fix |
|---|---|---|
| `PortVar Parse error` | Missing space before `(`, or malformed port | `any (msg:` · `[80,443]` |
| `Unmatch quote in rule option` | `:` instead of `;`, or unclosed quote | `"text"; sid:` |
| `SID ... duplicates previous rule` | Two rules with the same `sid` | Renumber, or comment out the redundant |
| `No preprocessors configured` | `-c local.rules` instead of `snort.conf` | Remove `http_*`, or use `snort.conf` |
| **`0 alerts` without error** | **Logic error**, not syntax | Compare the rule to the real pcap (`tcpdump -A`) |

### Common-error checklist

- Space between each field, and before `(`
- Port list in brackets: `[80,443]`
- Direction `->` or `<>` — never `<-`
- Source port present even for ICMP (`any`)
- `;` not `:` to end each option
- `sid` unique and ≥ 1,000,000, `rev` present, `msg` present
- `content` case correct, or `nocase` added

---

## Reusable templates

```
# File extension in an HTTP URI
alert tcp any any -> any 80 (msg:".torrent file"; content:".torrent"; nocase; http_uri; sid:1000001; rev:1;)

# Detection by payload size
alert tcp any any -> any any (msg:"Payload 770-855 bytes"; dsize:770<>855; sid:1000003; rev:1;)

# SMB access with session state (basis of EternalBlue)
alert tcp any any -> any 445 (msg:"IPC$ access"; flow:to_server,established; content:"\\IPC$"; sid:1000004; rev:1;)

# Detection with negation (Log4Shell evasion)
alert tcp any any -> any any (msg:"jndi without ldap"; flow:established,to_server; content:"${jndi:"; content:!"ldap://"; sid:1000006; rev:1;)
```

---

## See also

- [[../themes/26-defensive-firewall-ids]] — the full firewall / IDS chapter
- [[../themes/08-networking-traffic-analysis]] — inspecting the pcap Snort analyses
- [[../themes/31-notable-exploits]] — detecting EternalBlue and Log4Shell
