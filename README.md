# oscp-prep — Cybersecurity lab writeups & study notes

Self-taught offensive-security learner working toward the **OSCP / CPTS**, documenting
every lab as a **methodology-first case study**.

All work is performed against **authorized, deliberately vulnerable lab environments**
(TryHackMe, Hack The Box). No flags, hashes, or credentials are published here — only
methodology, reasoning, detection, and remediation.

---

## Writeups — the proof

Case studies built around three questions: **how the attack works, how to detect it,
how to fix it.**

- **[EternalBlue (MS17-010)](writeups/eternalblue-ms17-010/)** — SMBv1 remote code
  execution to SYSTEM, with Snort detection, Windows event IDs, and a prioritized
  remediation plan.
- **[Metasploit capstone — payload delivery to SYSTEM](writeups/metasploit-payload-delivery/)**
  — `msfvenom` → SMB delivery → Meterpreter → credential dumping, solved under an
  **HTTP/S-only egress** constraint. Includes the debugging story and the defensive view.

*More on the way: Shells & Listeners, Password Attacks.*

---

## Reference & tracking — the engine room

- **`GRIMOIRE.md`** — personal command & concept reference (the toolbox).
- **`GRIMOIRE-PYTHON.md`** — Python for security scripting.
- **`ROADMAP.md`** / **`SUIVI.md`** — study roadmap, checkpoints, and progress log.
- **`grimoire-cyber/`** — extended reference library by theme.
- **`quiz/`** — self-assessment quizzes.

---

## Focus areas

Penetration testing · Active Directory · network & web exploitation · post-exploitation
· **detection & defensive awareness (purple perspective)**.

## Toolbox

`nmap` · Metasploit / `msfvenom` · `netcat` / `socat` · Hydra · John / hashcat ·
Gobuster / ffuf · Wireshark / tcpdump · Snort.

---

## Ethics

Every technique documented here was practiced **only on systems I am explicitly
authorized to test**. These writeups teach method and defense; they never disclose lab
answers, flags, or credentials.
