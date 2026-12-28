# From a guest share to SYSTEM: msfvenom payload delivery (Metasploit capstone)

**Author:** Abdoulaye Coulibaly
**Skills:** payload generation (`msfvenom`), reverse HTTP/S handlers, egress-aware C2,
SMB delivery, Windows post-exploitation, credential dumping, detection & remediation.

> **Scope & ethics.** This chain was executed against a **deliberately vulnerable
> TryHackMe lab machine that I was authorized to attack**. Lab-specific answers — the
> recovered password hash and the flag value — are **deliberately redacted**. This is a
> methodology case study, not a copy-paste attack recipe.

---

## Summary

| | |
|---|---|
| **Goal** | Gain a shell on a Windows host, dump local credentials, retrieve a flag. |
| **Entry vector** | A **guest-writable SMB share** on the target. |
| **Environment constraints** | A scheduled task **deletes (and triggers) uploaded executables**; the target allows **outbound HTTP/S traffic only**. |
| **Payload** | Stageless Windows x64 Meterpreter over **reverse HTTP on port 443**. |
| **Result** | Interactive Meterpreter session → SAM credential dump → flag retrieved. |
| **Core lesson** | A reverse shell is a *contract*: payload, LHOST and LPORT must match on both ends, and the listener must exist **before** the payload runs. |

---

## The constraints shaped every decision

The scenario looked simple — "get a shell, dump hashes, find the flag" — but three
details in the brief dictated the entire approach. Reading them *before* typing a single
command is the real exercise.

1. **"Outbound HTTP/S traffic only."** A default `reverse_tcp` on port 4444 would be
   dropped: the firewall filters by port. The call-back had to leave on a port the
   firewall expects — **443** — and, to blend in further, look like web traffic. That
   pointed to a **`reverse_http` / `reverse_https`** payload on **LPORT 443** rather than
   a raw TCP shell on 4444.
2. **"A scheduled task deletes uploaded executables."** The payload would not survive
   long on disk, and it would be **auto-executed** shortly after upload. Consequence:
   the **listener has to be running and waiting before delivery** — there is no second
   chance to "set up the catch" after the file lands.
3. **"Guest-writable share."** Delivery didn't need an exploit — it needed an anonymous
   **SMB write** to a world-writable share.

---

## How the attack works

The `msfvenom` workflow is the manual version of what an exploit module does
automatically: **generate → deliver → catch → interact.**

- **Generate.** A **stageless** Meterpreter payload (the `_` variant, e.g.
  `meterpreter_reverse_http`) is self-contained — it connects back in one shot, which is
  more reliable for a dropped file than a staged payload that must fetch a second stage.
  Platform, architecture, `LHOST`, `LPORT` and output format (`exe`) are baked in at
  generation time.
- **Deliver.** The executable is written to the guest-writable share with a Metasploit
  SMB upload auxiliary module (anonymous `guest` user).
- **Catch.** `exploit/multi/handler` listens for the call-back. The handler's `PAYLOAD`,
  `LHOST` and `LPORT` must be **identical** to what was baked into the file.
- **Interact.** Once the scheduled task runs the file, the host beacons back over 443 and
  a Meterpreter session opens.

---

## The attack chain

```
msfvenom (stageless, reverse_http, :443)
        │  generate
        ▼
SMB write to guest-writable share  ──►  scheduled task auto-executes the .exe
        │                                        │
        │ deliver                                │ call-back over :443 (looks like HTTPS)
        ▼                                        ▼
exploit/multi/handler (PAYLOAD/LHOST/LPORT match)  ──►  Meterpreter session
        │  post-exploitation
        ▼
privilege check → SAM credential dump → flag retrieval
```

| Stage | Action | MITRE ATT&CK |
|---|---|---|
| Resource development | Generate a custom payload with `msfvenom` | T1587.001 — Develop Capabilities: Malware |
| Delivery | Write the payload to a guest-writable SMB share | T1021.002 — Remote Services: SMB/Windows Admin Shares · T1105 — Ingress Tool Transfer |
| Execution | Scheduled task runs the dropped executable | T1053.005 — Scheduled Task/Job (environment-triggered) |
| Command & control | Meterpreter beacon over HTTP on 443 | T1071.001 — Application Layer Protocol: Web Protocols |
| Privilege escalation | Elevate to SYSTEM before touching the SAM | T1134 — Access Token Manipulation |
| Credential access | Dump local account hashes from the SAM | T1003.002 — OS Credential Dumping: SAM |

---

## What the lab taught me

This is the part a tool never teaches — it only comes from doing it and getting it wrong.

- **The listener died silently and I didn't notice.** I started the handler in the
  foreground, then pressed `Ctrl+C` to get my prompt back so I could run the upload. That
  `Ctrl+C` **killed the handler.** I delivered the payload with nothing listening, the
  host called back into the void, and the scheduled task then deleted the file. Zero
  sessions, no error message. `jobs -l` showing **"No active jobs"** was the clue.
- **Order is not optional.** The fix was to background the handler (`run -j`) **first**,
  confirm it with `jobs -l`, and only then deliver. Listener before payload — always.
- **A reverse shell is a strict contract.** Payload type, `LHOST` and `LPORT` must match
  byte-for-byte on both ends. A mismatch (TCP vs HTTP, wrong port) fails **silently** —
  the hardest kind of bug, because nothing tells you it's wrong.
- **Path quoting on Windows bit me during the flag hunt.** In the Meterpreter shell,
  backslashes are escape characters and spaces split arguments. `cat C:\Users\...` failed
  until I used forward slashes and quoted the full path:
  `cat "C:/Users/Administrator/.../flag.txt"`.

---

## Detecting it

The chain is loud if you know where to look. For each attacker action there is a
defender signal.

- **Delivery:** an **anonymous/guest SMB session writing an executable** to a
  world-writable share. Audit object access on file shares; alert on `.exe` writes by
  anonymous sessions (Windows Security event **5145** — a network share object was
  accessed).
- **Execution:** a process spawned by the scheduled task from a **world-writable
  directory** — unusual parentage worth flagging (Sysmon event **1** — process creation).
- **Command & control:** an outbound connection on **443 that is not really TLS**, or a
  beacon with an anomalous User-Agent / JA3 fingerprint and regular timing. Port 443
  being open is not proof the traffic is legitimate HTTPS — **inspect, don't trust the
  port.**
- **Credential access:** access to the **SAM registry hive** / suspicious handle to
  `lsass`-related objects (Sysmon event **10**; Windows **4624/4672** for the elevated
  logon that precedes it).

> An alert is a lead, not a verdict — correlate several signals before calling it an
> incident.

---

## Responding to it (PICERL)

- **Preparation** — share auditing and egress monitoring must exist *before* the event.
- **Identification** — correlate the SMB write, the scheduled-task execution, and the
  outbound 443 beacon.
- **Containment** — isolate the host from the network; kill the C2 session.
- **Eradication** — remove the dropped artifact and any persistence; the scheduled task
  that auto-ran executables is itself a liability to review.
- **Recovery** — rotate every local credential exposed by the SAM dump; rebuild if
  integrity is in doubt.
- **Lessons learned** — close the guest-writable share and tighten egress.

---

## Fixing it

| Priority | Fix | Why it breaks this chain |
|---|---|---|
| High | Remove **anonymous/guest write** access to SMB shares; least-privilege share ACLs | Kills the delivery vector outright |
| High | **Egress filtering with TLS inspection** — treat 443 as untrusted until inspected | Stops the "looks like HTTPS" call-back from leaving |
| High | **Application allowlisting** (WDAC / AppLocker) | Blocks execution of an unsigned dropped binary |
| Medium | Audit scheduled tasks that execute files from writable directories | Removes the auto-execution trigger |
| Medium | **Credential Guard** / restrict SAM & LSASS access | Denies or alerts on the credential dump |
| Medium | Disable legacy SMBv1; enforce SMB signing | Reduces the share attack surface |

Defense in depth: each control above independently breaks the chain, so a single
misconfiguration doesn't hand an attacker SYSTEM.

---

## What I take away

- **Read the constraints first.** The egress rule and the scheduled task decided the
  payload type, the port and the *order* of operations — before any command.
- **A silent failure is still a failure.** Most "it didn't work" moments here produced no
  error at all. Verifying state (`jobs -l`, matching the handler to the payload) beats
  guessing.
- **Every offensive step leaves a defensive signal.** Writing the detection and
  remediation taught me more than landing the shell did.

---

## References

- Rapid7 — Metasploit `multi/handler` and `msfvenom` documentation
- MITRE ATT&CK — T1105, T1021.002, T1071.001, T1003.002, T1134
- Microsoft — SMB security hardening and Credential Guard guidance
