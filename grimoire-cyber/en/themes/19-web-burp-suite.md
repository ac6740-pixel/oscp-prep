---
title: "Web — Burp Suite"
theme: "Web & Offensive"
level: "Intermediate"
language: en
related_rooms:
  - "Burp Suite: The Basics"
tags: [web, burp, proxy, intercept, repeater, intruder, decoder, scope]
updated: 2026-09-20
---

# Web — Burp Suite

> **In one sentence.** Burp Suite is the web hacker's **workbench**: a proxy that sits between your
> browser and the server, letting you **see, stop, modify and replay** every request. It is the
> tool that materialises all of chapter 16: since client-side security is an illusion, Burp gives
> you the power to talk to the server **directly**, forging whatever request you want.

**Guiding analogy.** Without Burp, your browser sends requests too fast for you to touch them. Burp
is a **checkpoint on the road** between the browser and the server: every vehicle (request) stops,
you inspect it, change its cargo, let it go — or send ten modified copies. You go from spectator to
**master of the traffic**.

---

## 1. The principle: an intercepting proxy

Burp is set up as a **proxy**: the browser sends all its traffic to Burp (by default
`127.0.0.1:8080`), which forwards it to the server — after letting you examine it. For HTTPS, Burp
installs its own **certificate** (chapter 07) to decrypt and re-encrypt the traffic in passing (a
MITM **you** control on your own traffic).

> **The click.** Once Burp is in place, there is no more "field that only accepts digits", no more
> "disabled button", no more "validation". All of that lived in the browser; Burp intercepts the
> request **after** the browser and **before** the server. You send what you want. It is the
> practical translation of the principle: the server never receives "the form", it receives **bytes
> you control**.

---

## 2. The essential modules

| Module | Role | Typical use |
|---|---|---|
| **Proxy** | Intercept and modify requests on the fly | See/alter what the browser sends |
| **Repeater** | Replay and modify **one** request, again and again | Test an injection manually |
| **Intruder** | **Automate** sending many varied requests | Brute force, parameter fuzzing |
| **Decoder** | Encode/decode (Base64, URL, hex…) | Handle encoded data |
| **Comparer** | Compare two responses byte by byte | Blind injection (spot the difference) |
| **Target / Site map** | Map the application | Overview, define the scope |

---

## 3. The Proxy — intercepting

The **Proxy** module is the core. With "Intercept" on, each request **stops** before reaching the
server: you read it, modify it, forward it (*Forward*) or discard it (*Drop*).

```
Browser → [Burp Proxy: STOP, you modify] → Server
```

> **Think like an operator — the moment of modification.** This is where you bypass client
> validation (chapter 17). The form only accepts digits? You type "123", Burp intercepts, you
> replace with `' OR '1'='1' -- `, you forward. The JavaScript validation already happened
> **before** Burp; it protects nothing. You send the server what the form forbade it.

---

## 4. Repeater — the manual-injection workbench

**Repeater** is where you refine an attack. You send a request there (right-click → *Send to
Repeater*), then **modify and resend it at will**, watching each response.

> **Think like an operator — the exploitation cycle.** Repeater is the workbench of SQL injection
> (chapter 18) and any manipulation: send `?id=1`, observe; send `?id=1'`, observe the error; send
> `?id=1 UNION SELECT ...`, read the data. Each iteration refines the payload without touching the
> browser. It is the lab where you turn a hunch ("this parameter might be injectable") into
> confirmed exploitation.

---

## 5. Intruder — automation

**Intruder** sends **many** requests, varying one or more positions — for brute force, fuzzing,
enumeration. You mark the positions to vary (`§`), load a list (*payloads*), Burp sends everything
and tabulates the responses.

Attack types: **Sniper** (one position, one list), **Cluster bomb** (several positions, all
combinations), etc.

> **Think like an operator — spotting success in the noise.** When brute-forcing a login form, all
> responses look alike, except **one**: the correct password's (different size, 302 code instead of
> 200, distinct message). Intruder tabulates **the length and status code** of each response; you
> sort on that column and the anomaly jumps out. It is the same principle as chapter 01's `sort |
> uniq -c`: surface what differs. (Burp Community throttles Intruder's speed — for volume, use
> `ffuf`/`wfuzz`, chapter 20.)

---

## 6. Scope, Decoder, Comparer

- **Scope.** You define **what you are allowed to test** (the target domain) so as not to send
  out-of-mandate requests — a **legal and ethical** stake as much as a practical one. Burp can
  restrict itself to the defined scope.
- **Decoder.** Encode/decode on the fly: Base64, URL-encoding, hex (chapter 12). Essential to
  prepare a payload or read encoded data.
- **Comparer.** Places two responses side by side and highlights the differences — the weapon of
  blind injection (chapter 18): spotting the micro-variation between a "true" and a "false"
  response.

---

## 7. Disobey

- **You are told "this form validates the data".** It validates it **before** Burp. You type valid,
  Burp intercepts, you replace with your payload. The server receives the invalid.
- **You are told "this request is only sent once".** Repeater replays it a thousand times, each
  time different. Nothing forces you to follow the scenario the interface planned.
- **You are told "this parameter is hidden/read-only".** In the intercepted request, everything is
  editable: `hidden` fields, cookies, headers, the method. The "hidden" exists only in the
  browser's rendering, not in the bytes.
- **You are told "HTTPS prevents seeing the request".** Burp's certificate decrypts **your own**
  traffic (chapter 07). Encryption protects against a third party, not against you on your machine.

> **Principle.** Burp Suite is the software embodiment of all offensive web: it removes the illusion
> that the interface enforces rules. Between the browser (which the developer decorated) and the
> server (which makes the decisions), Burp installs **your** will. Any defence that rested on "the
> user will go through our form" collapses the day the operator plugs in a proxy. The real question
> is never "what does the interface allow?" but "what does the server accept?" — and Burp is the
> tool to ask it directly.

---

## Key takeaways

1. **Burp is a proxy** between browser and server: see, stop, modify, replay.
2. **Proxy/Intercept**: bypass any client-side validation (it happens before Burp).
3. **Repeater**: the manual-injection workbench (refine a payload, iterate).
4. **Intruder**: automate (brute force, fuzzing); spot success by size/status code.
5. **Decoder** (Base64/URL/hex) and **Comparer** (blind injection) complete the kit.
6. **Scope**: stay within the authorised perimeter (legal and ethical).
7. HTTPS does not hide your own request from you (Burp certificate).

---

## See also

- [[16-web-fundamentals]] — requests, headers, cookies (what Burp manipulates)
- [[17-web-javascript]] — the client validation Burp bypasses
- [[18-web-sql-injection]] — the injection you refine in Repeater
- [[20-web-enumeration]] — ffuf/Gobuster for high-volume fuzzing
- [[07-networking-secure-protocols]] — the TLS certificate Burp uses
- Room note: [[../rooms/burp-suite-the-basics]]
