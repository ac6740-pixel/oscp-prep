# Writeups

Methodology-first case studies from **authorized labs**. Each one answers three
questions: how the attack works, how to detect it, how to fix it.
**No flags, hashes, or credentials — method only.**

| Writeup | Topic | Key skills |
|---|---|---|
| [EternalBlue (MS17-010)](eternalblue-ms17-010/) | SMBv1 RCE → SYSTEM | exploitation, MITRE mapping, Snort, incident response |
| [Metasploit capstone — payload delivery](metasploit-payload-delivery/) | `msfvenom` → SMB → Meterpreter → credential dump | payload generation, handlers, egress-aware C2, post-exploitation |

*Planned next: Shells & Listeners (reverse/bind, socat TTY, TLS shells), Password Attacks
(wordlists, hash cracking, credential profiling).*
