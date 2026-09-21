---
title: "Web — Fundamentals (HTTP, Requests, Headers)"
theme: "Web & Offensive"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Web Application Basics"
tags: [web, http, url, request, headers, cookies, session, methods, status]
updated: 2026-09-20
---

# Web — Fundamentals (HTTP, Requests, Headers)

> **In one sentence.** The web is the largest attack surface in the world: every site is an
> application exposed to the Internet, made of code, databases and misplaced trust.
> Understanding **how a browser talks to a server** — the requests, the headers, the cookies —
> is understanding where and how you inject, hijack, and bypass.

**Guiding analogy.** A web application is a **restaurant**. The *front end* (HTML, CSS,
JavaScript) is the dining room: what the customer sees, the menu, the decor. The *back end*
(server, database) is the kitchen: where things are really prepared, invisible to the customer.
The **HTTP** protocol is the waiter carrying orders from the room to the kitchen and bringing
back the dishes. The attacker always asks: **what happens in the kitchen when I send an
impossible order?**

---

## 1. Front end vs back end — the two halves

| | Front end (client side) | Back end (server side) |
|---|---|---|
| Where does it run? | In **your browser** | On the remote **server** |
| Languages | HTML, CSS, **JavaScript** | PHP, Python, Node, Java, SQL databases |
| Under your control? | **Yes, entirely** | No (but you reach it via requests) |
| Role | Display, interactions, "comfort" validation | Real logic, data, authentication |

> **The principle that governs all offensive web.** The front end runs **on your machine** — so
> you fully control it: you can read it, modify it, ignore it. Any "security" implemented client-
> side (a JavaScript validation, a greyed-out button, a hidden field) is only a **suggestion for
> the obedient user**. The only control that counts is **server-side**. This is the source of
> half of web flaws: developers trusting what the browser sends back. Developed in
> [[17-web-javascript]].

---

## 2. The anatomy of a URL

```
https://user:pass@www.example.com:443/path/page?id=42&sort=name#section
└─┬─┘   └───┬───┘ └──────┬───────┘ └┬┘└───┬───┘ └──────┬──────┘└──┬──┘
scheme  credentials     host      port  path        query      fragment
```

| Component | Role | Interest to the operator |
|---|---|---|
| **Scheme** | `http` / `https` | Cleartext vs encrypted |
| **Host** | The domain or IP | The target |
| **Port** | Default 80/443 | A service may listen elsewhere |
| **Path** | The requested resource | Hidden directories, endpoints (chapter 20) |
| **Query** | `?key=value` | **The parameters to manipulate** (injection!) |
| **Fragment** | `#section` | Client-side only (never sent to the server) |

> **Think like an operator — parameters are the door.** Everything after the `?` (`?id=42`,
> `?page=home`, `?file=doc.pdf`) is a **user input** the server processes. That is where you
> inject: `?id=42'` (SQL injection), `?file=../../etc/passwd` (path traversal),
> `?url=http://169.254.169.254/` (SSRF, chapter 11). The first reflex on a URL: "which
> parameters can I manipulate?".

---

## 3. HTTP — the request/response conversation

HTTP works in a **request → response** cycle: the client asks, the server answers. Each exchange
is independent (HTTP is *stateless* — hence cookies, §5).

**An HTTP request:**

```http
POST /login HTTP/1.1
Host: www.example.com
User-Agent: Mozilla/5.0
Cookie: session=abc123
Content-Type: application/x-www-form-urlencoded
Content-Length: 29

username=ablo&password=secret
└──────── body ────────┘
```

**An HTTP response:**

```http
HTTP/1.1 200 OK
Server: nginx/1.18.0
Set-Cookie: session=xyz789; HttpOnly
Content-Type: text/html

<html>...</html>
```

---

## 4. The HTTP methods

| Method | Role | Restaurant analogy |
|---|---|---|
| **GET** | Retrieve a resource (parameters in the URL) | Read the menu |
| **POST** | Send data (in the body) | Place an order |
| **PUT** | Create/replace a resource | Force a dish onto the menu |
| **DELETE** | Delete a resource | Remove a dish |
| **PATCH** | Partially modify | Modify a dish |
| **HEAD** | Like GET but no body (headers only) | Ask for the bill without the food |
| **OPTIONS** | Which methods are allowed? | Ask what is possible |

> **Think like an operator — the forgotten methods.** A developer often protects the visible GET
> and POST, but forgets that `PUT` or `DELETE` remain **enabled** on the server. An `OPTIONS`
> reveals the accepted methods; an allowed `PUT` can let you **upload a web shell** (chapter 10).
> Never assume only the methods used by the interface are available — the server often accepts
> others.

---

## 5. Cookies and sessions — state on top of statelessness

HTTP remembers nothing between two requests. To recognise you after login, the server gives you
a **session cookie** (via `Set-Cookie`), which your browser returns on every request (`Cookie:`).
This cookie **is** your proof of identity.

> **Think like an operator — steal or forge the session.** Since the session cookie proves
> identity, seizing it = impersonating the victim **without a password** (*session hijacking*).
> The vectors:
> - **XSS** (chapter 17) to steal the cookie via JavaScript — unless the cookie is `HttpOnly`
>   (inaccessible to JS).
> - **Interception** in cleartext (HTTP) or MITM.
> - **Predictable or poorly signed cookies** you **forge** (a `role=user` you change to
>   `role=admin`).
>
> The `HttpOnly` (invisible to JS), `Secure` (HTTPS only) and `SameSite` (anti-CSRF) attributes
> are the defences — their absence is a flaw.

---

## 6. Status codes

The server sums up each request's fate with a three-digit code:

| Class | Meaning | Telling examples |
|---|---|---|
| **1xx** | Information | 101 Switching Protocols |
| **2xx** | Success | **200** OK, 201 Created |
| **3xx** | Redirection | 301/302 Redirect |
| **4xx** | **Client** error | **401** Unauthenticated, **403** Forbidden, **404** Not found |
| **5xx** | **Server** error | **500** Internal error |

> **Think like an operator — read between the codes.** Codes are an information leak. A **403**
> (forbidden) on a page says "it exists, but you're not allowed" — far more interesting than a
> **404** ("doesn't exist"). Distinguishing 401/403/404 during enumeration (chapter 20) reveals
> what exists and what is protected. A **500** triggered by a weird input (`?id=42'`) often
> betrays an unhandled **SQL error** — an injection signal (chapter 18).

---

## 7. Security headers

The server can send **headers** that harden the browser. Their **absence** is as many
opportunities for the attacker:

| Header | Protects against | Its absence allows |
|---|---|---|
| `Content-Security-Policy` (CSP) | XSS, script injection | Easier JS injection |
| `Strict-Transport-Security` (HSTS) | HTTP downgrade (SSL stripping) | Forcing the victim to cleartext HTTP |
| `X-Frame-Options` | Clickjacking | Trapping the victim in an iframe |
| `X-Content-Type-Options` | MIME sniffing | Executing a disguised file |
| `Set-Cookie: HttpOnly; Secure` | Cookie theft | Stealing the session via XSS |

> **Think like an operator — the header audit.** The first look at a web target includes its
> response headers (via `curl -I`, Burp, or the browser tools). Each **missing** header is a
> door left ajar: no CSP = easier XSS, no HSTS = SSL stripping possible, cookie without
> `HttpOnly` = theft via XSS. The header configuration tells the site's security maturity.

---

## 8. Disobey

- **You are told "this field only accepts digits".** That is **client-side** validation. The
  server receives what *you* send: intercept the request (Burp, chapter 19) and put letters, SQL,
  whatever you want. The real control is somewhere other than where you were shown it.
- **You are told "this parameter isn't meant to be modified".** Anything travelling through the
  URL or body is modifiable: `?id=42` becomes `?id=43` (accessing someone else's data — *IDOR*),
  `role=user` becomes `role=admin`. The server must re-verify; often it does not.
- **You are told "the Delete button only shows for admins".** The button is hidden client-side,
  but the **request** `DELETE /article/5` still exists. You send it directly, without the button.
- **You are told "this page is password-protected".** Maybe the page — but the **API** it calls
  (`/api/users`) may be open. You skip the interface and talk directly to the back end.

> **Principle.** The web rests on systematically misplaced trust: the server believes what the
> browser sends it, while the browser is **entirely under the operator's control**. Every client-
> side validation, every hidden button, every "hidden" parameter is an assumption about the
> user's behaviour. The operator is not that user: they forge their own requests. Offensive web
> is talking to the server **directly**, without going through the room the developer decorated
> for you.

---

## Key takeaways

1. **Front end = your machine** (controllable); **back end = server** (the real control).
2. **Client-side security does not exist**: only the server can validate.
3. **The parameters after `?`** are the injection door (SQL, LFI, SSRF).
4. **Methods**: GET/POST visible, but PUT/DELETE often forgotten and active.
5. **The session cookie IS the identity**: stealing it (XSS) or forging it = impersonation.
6. **Status codes**: 403 (exists, forbidden) ≠ 404 (absent); 500 = injection signal.
7. **Missing security headers** = as many doors (CSP, HSTS, HttpOnly).

---

## See also

- [[17-web-javascript]] — client-side code and why you do not trust it
- [[18-web-sql-injection]] — injecting into the parameters
- [[19-web-burp-suite]] — intercepting and forging requests
- [[20-web-enumeration]] — discovering paths, subdomains, endpoints
- [[21-owasp-top-10]] — the classification of web flaws
- [[07-networking-secure-protocols]] — HTTPS, HSTS in depth
- Room note: [[../rooms/web-application-basics]]
