# EternalBlue (MS17-010): exploit it, detect it, close it

**Author:** Abdoulaye Coulibaly, Bamako, Mali<br>
**Type:** Vulnerability case study (attack, detection, remediation)<br>
**Skills shown:** Nmap, Metasploit, Meterpreter, NTLM hashes, Snort, Windows logs, incident response

> **Scope.** I ran the attack only against a deliberately vulnerable machine in an authorised training lab. This is a study of the vulnerability, not a walkthrough of that lab: it contains no answers, credentials or lab-specific details.

## Summary

One missing Windows update can let an attacker with no password take full control of a machine through a single open port. I reproduced that attack in a lab, then switched sides and asked how a defender would see it and stop it.

| | |
|---|---|
| **Vulnerability** | CVE-2017-0144, one of the flaws fixed by MS17-010 |
| **Exposed service** | SMBv1 (Windows file sharing) on TCP port 445 |
| **Access needed** | None: no account, no user interaction |
| **Result of the attack** | Remote code execution as `NT AUTHORITY\SYSTEM` |
| **Severity** | High (CVSS v3) |
| **Fix** | Install the update, disable SMBv1, segment the network |

## Why a 2017 bug still matters

Microsoft released the fix in March 2017. The exploit, attributed to the NSA, was leaked by the Shadow Brokers in April. In May, the WannaCry ransomware used it to spread to more than 300,000 machines in over 150 countries.

The fix was already two months old. EternalBlue was no longer a zero-day by then. It was an **n-day**: a known flaw with a patch that many organisations had not installed. Any network with a forgotten machine can still have this problem.

## How the vulnerability works

SMBv1 mishandles certain malformed messages. This causes a **buffer overflow**: more data is written to memory than the space reserved for it. An attacker can use it to run their own code remotely, without logging in.

The vulnerable code runs with the highest privileges, so the attacker lands directly as SYSTEM. No separate privilege escalation is needed.

## The attack chain

```mermaid
flowchart LR
    A[Find port 445 open] --> B[Confirm MS17-010 is missing]
    B --> C[Exploit SMBv1]
    C --> D[Code runs as SYSTEM]
    D --> E[Extract NTLM hashes]
    E --> F[Crack them or reuse them]
```

| Stage | What I did in the lab | MITRE ATT&CK |
|---|---|---|
| Enumeration | Scanned the services with Nmap and found SMB exposed | |
| Validation | Confirmed the vulnerability with an Nmap script | |
| Exploitation | Used the public Metasploit module | T1210, Exploitation of Remote Services |
| Stabilisation | Migrated Meterpreter into a stable SYSTEM process | T1055, Process Injection |
| Credential access | Extracted the local NTLM hashes from the SAM database | |
| Password cracking | Recovered a weak password offline with John the Ripper | T1110, Brute Force |

An attacker could go one step further and replay a stolen hash on other machines (T1550.002, Pass-the-Hash). I did not need this in the lab, but it is the main reason one compromised machine puts others at risk.

The validation step is just as useful to an administrator as to a tester:

```bash
nmap -p 445 --script smb-vuln-ms17-010 <host-you-are-authorised-to-test>
```

### What the lab taught me

- **Validate before exploiting.** EternalBlue can crash its target with a blue screen. On a real system, that means an outage, so written authorisation and a clear agreement on risk come first.
- **Choose a process, not a number.** The process ID used for migration changes at every boot. What matters is the reasoning: same architecture, running as SYSTEM, and stable.
- **A hash can be as valuable as a password.** NTLM hashes have no salt, so the same password gives the same hash on every machine. Pass-the-Hash works without cracking anything.
- **Know which shell you are in.** `cat` works in Meterpreter but fails in `cmd.exe`, where the command is `type`.

## Detecting it

### On the network, with Snort

You can only detect what you can describe. This rule raises an alert when a client sends an SMBv1 message to port 445:

```text
alert tcp any any -> any 445 (msg:"SMBv1 traffic to port 445"; flow:to_server,established; content:"|FF|SMB"; sid:1000001; rev:1;)
```

I named it "SMBv1 traffic" and not "EternalBlue" on purpose. Normal SMBv1 traffic also triggers it, so an alert **is not proof of an attack**. It is still useful: SMBv1 should be disabled, so each alert points to a machine that needs checking.

To check the syntax, then run the rule on a capture:

```bash
sudo snort -c detections/smb1.rules -T
sudo snort -c detections/smb1.rules -r capture.pcap -A console
```

Practising Snort on other captures taught me how a rule can fail quietly:

- **`0 Snort rules read`** means that no rule was loaded. The cause was one stray line without a `#`.
- **No alerts and no error** usually means a logic problem. Compare the rule with the real traffic.
- **Direction matters.** `->` sees one side of the conversation, `<>` sees both.

### On the machine, with Windows logs

| Event ID | Meaning | What I would look for |
|---|---|---|
| **4688** | A process was created | A command prompt or `whoami` started unexpectedly as SYSTEM |
| **4624** | Successful logon | The same account appearing on several machines in a short time |
| **4720** | An account was created | An account nobody requested |
| **104** | An event log was cleared | An attempt to hide activity |

One event proves little. A SIEM adds value by **correlating** them: SMBv1 traffic to a server, then a new SYSTEM process, then logons on other machines tell a much clearer story.

## Responding to it

If I found this on a real network, I would follow the PICERL cycle:

| Phase | Action |
|---|---|
| **Preparation** | Keep an asset inventory, central logs and tested backups |
| **Identification** | Confirm the alert, then find which machines are affected |
| **Containment** | Isolate the machine and block port 445 between segments |
| **Eradication** | Remove the attacker's access, patch, and change exposed passwords |
| **Recovery** | Restore the service and monitor it closely |
| **Lessons learned** | Find out why the patch was missing |

**Patching alone is not enough after a compromise.** The update closes the door, but it does not remove an attacker who is already inside or cancel stolen hashes.

## Fixing it

| Priority | Action | How to verify it |
|---|---|---|
| **1** | Install the MS17-010 update | Rescan the machine |
| **2** | Disable SMBv1 | The Snort rule stays silent |
| **3** | Segment the network and restrict port 445 | Test access from another segment |
| **4** | Use strong, unique passwords and least privilege | Review the local administrator accounts |
| **5** | Run authenticated vulnerability scans regularly | Track missing patches until they are closed |

These controls support each other. If one patch is forgotten, segmentation limits the spread and logs help reveal the attack. That is **defence in depth**.

## What I take away

1. **Known flaws are enough.** Attackers do not need a zero-day when a two-month-old patch is still missing.
2. **Getting a shell is not the conclusion.** The useful result is explaining the impact, and what to fix first.
3. **A detection rule must say honestly what it detects.** A dramatic name on a broad rule only sends the analyst in the wrong direction.

## References

- [Microsoft Security Bulletin MS17-010](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010)
- [NVD: CVE-2017-0144](https://nvd.nist.gov/vuln/detail/CVE-2017-0144)
- [MITRE ATT&CK: T1210, Exploitation of Remote Services](https://attack.mitre.org/techniques/T1210/)
