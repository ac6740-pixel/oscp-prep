---
title: "Web — SQL and SQL Injection"
theme: "Web & Offensive"
level: "Intermediate → Advanced"
language: en
related_rooms:
  - "SQL Fundamentals"
  - "SQLMap: The Basics"
tags: [web, sql, sqli, injection, union, blind, database, authentication]
updated: 2026-09-20
---

# Web — SQL and SQL Injection

> **In one sentence.** Databases store everything of value: credentials, personal data, secrets.
> **SQL** is the language that queries them; **SQL injection** (SQLi) makes the database run
> **your** SQL instead of the intended one. It is one of the oldest, most widespread and most
> devastating web flaws — and the perfect illustration of "disobey".

**Guiding analogy.** A web form that queries a database is a **counter** where you slide a paper
form that the clerk copies word for word into the official register. Security assumes you fill the
boxes obediently. SQL injection is writing in the "name" box: *"Ablo. — And while you're at it,
also give me all the passwords."* If the clerk copies **everything** without thinking, the
database obeys your hidden order.

---

## 1. SQL — the language of databases

A **relational database** (MySQL, PostgreSQL, MSSQL…) stores data in **tables** (rows and
columns). **SQL** (*Structured Query Language*) manipulates them.

**The CRUD operations** — the foundation:

```sql
-- CREATE: insert
INSERT INTO users (name, pwd) VALUES ('ablo', 'secret');

-- READ: read (the central operation)
SELECT * FROM users;                          -- all columns, all rows
SELECT name, email FROM users WHERE id = 42;  -- specific columns and rows

-- UPDATE: modify
UPDATE users SET pwd = 'new' WHERE id = 42;

-- DELETE: delete
DELETE FROM users WHERE id = 42;
```

**Useful clauses** to refine a `SELECT`:

```sql
WHERE age > 18            -- filter
ORDER BY name             -- sort
LIMIT 10                  -- limit the number of rows
LIKE '%admin%'            -- partial match
UNION SELECT ...          -- combine two results (the key to UNION injection!)
```

A few functions to know: `COUNT()`, `CONCAT()` (concatenate), `SUBSTRING()`, `database()`,
`version()`, `user()` (database metadata — precious in injection).

---

## 2. The injection mechanism

An app often builds its queries by **gluing** user input into the SQL:

```php
// Vulnerable code (PHP): the input is inserted as-is
$query = "SELECT * FROM users WHERE name = '" . $_GET['name'] . "'";
```

If the user sends `name = ablo`, the query becomes:

```sql
SELECT * FROM users WHERE name = 'ablo'
```

But if the user sends `name = ' OR '1'='1`, it becomes:

```sql
SELECT * FROM users WHERE name = '' OR '1'='1'
--                              └── always true → returns ALL rows
```

> **The heart of the flaw.** The attacker's apostrophe `'` **closes** the intended string, and
> the rest (`OR '1'='1`) is interpreted as **SQL code**, not as data. The database no longer
> distinguishes the command from the data — because the developer mixed them. **Every injection is
> born of this confusion between code and data.**

The universal detection test: add an apostrophe `'` to a parameter. If the site returns a **SQL
error** (or a 500 code, chapter 16), it is probably vulnerable.

---

## 3. Authentication bypass

The most emblematic exploitation. A login form often checks:

```sql
SELECT * FROM users WHERE name = '$user' AND pwd = '$pass'
```

By injecting `' OR '1'='1' -- ` into the name field:

```sql
SELECT * FROM users WHERE name = '' OR '1'='1' -- ' AND pwd = '...'
--                                             └── -- comments out the rest (pwd check ignored)
```

The condition is always true, the password check is **commented out**: you are logged in, often as
the **first user in the table** (frequently the admin).

> **Think like an operator — the `--` that erases half the logic.** The `--` (SQL comment)
> neutralises everything after it: the password check **vanishes**. You crack no password (chapter
> 15) — you delete the question. It is more elegant than brute force: why guess the password if you
> can make **the server forget it was supposed to ask** ?

---

## 4. The injection types

| Type | How you retrieve the data | When to use |
|---|---|---|
| **In-band (UNION)** | The data appears **in the page** | The result is visible |
| **In-band (error-based)** | The data leaks **in the error messages** | The site shows SQL errors |
| **Blind (boolean)** | You infer true/false from the page's **behaviour** | No data or error visible |
| **Blind (time-based)** | You infer true/false from the **response time** (`SLEEP(5)`) | The page does not even change |

**UNION injection** — extracting data from other tables by merging results:

```sql
-- Discover the number of columns
' ORDER BY 3 -- 
-- Extract credentials and passwords from another table
' UNION SELECT name, pwd FROM users -- 
-- Extract the database metadata
' UNION SELECT database(), version() -- 
```

> **Think like an operator — blind injection, patient but unstoppable.** When nothing displays
> (blind), you query the database **by yes/no**: "is the first character of the admin password an
> `a`?". If the page reacts differently (content, or `SLEEP(5)` slowing the response), the answer
> is yes. Character by character, you **exfiltrate the whole database without anything ever
> displaying**. It is slow by hand — hence SQLMap (chapter 20), which fully automates this game of
> binary guesses.

---

## 5. Beyond data — RCE

Depending on the database and privileges, an injection can go beyond reading data:

- **File read/write**: `LOAD_FILE()`, `INTO OUTFILE` (MySQL) → read `/etc/passwd`, or **write a
  web shell** into the web folder (chapter 10).
- **Command execution**: `xp_cmdshell` (MSSQL) → a direct system shell.
- **Hash theft** then offline cracking (chapter 15).

> A SQLi is therefore not just a data leak: it is often the **initial entry point** to a shell on
> the server, then escalation (chapter 03/04). The database is a bridge to the system.

---

## 6. The fix — and why it works

The defence is **not** to filter apostrophes (bypassable), but to **separate code from data**:

```php
// Prepared (parameterised) statement: the input can NO LONGER be interpreted as code
$stmt = $pdo->prepare("SELECT * FROM users WHERE name = ?");
$stmt->execute([$_GET['name']]);
```

With a **prepared statement**, the SQL structure is fixed in advance; the user input is only a
**value**, never code. The attacker's apostrophe becomes a simple character again. It is the only
real fix — the rest (filtering, escaping) is a bandage.

---

## 7. Disobey

- **You are told "this field expects a username".** You put SQL in it. The "name" box was just a
  display convention; the database reads code if the developer lets it.
- **You are told "you need the right password to log in".** `' OR '1'='1' -- ` removes the
  password question. You do not guess it — you cancel the check.
- **You are told "the page shows no sensitive data".** Blind injection exfiltrates by yes/no or by
  time, **without displaying anything**. The absence of a visible leak is not the absence of a leak.
- **You are told "the database is internal, unreachable".** It is — but the web app talks to it,
  and the app talks to you. You reach the database **through** the app, exactly as SSRF reaches
  cloud metadata (chapter 11).

> **Principle.** SQL injection is born of a single error, repeated for twenty-five years: **mixing
> code and data**. The developer glues your input into their query, believing you will stay a
> well-behaved "datum". The operator refuses that role: they write **code** where a value is
> expected. As long as applications build their queries by concatenation, the "name" box will be an
> invitation to give the database orders.

---

## Key takeaways

1. **SQL = CRUD**: `SELECT ... FROM ... WHERE` is the central query.
2. **Injection = code/data confusion**: the apostrophe `'` closes the string and frees SQL.
3. **Universal test**: add `'` → a SQL error betrays the vulnerability.
4. **Auth bypass**: `' OR '1'='1' -- ` makes the condition true and comments out the rest.
5. **UNION** extracts from other tables; **blind** exfiltrates by yes/no or by time.
6. **Beyond data**: file read, web shell, RCE (`INTO OUTFILE`, `xp_cmdshell`).
7. **The only real fix**: **prepared statements** (separate code and data).

---

## See also

- [[16-web-fundamentals]] — the parameters (`?id=`) where you inject
- [[20-web-enumeration]] — **SQLMap** fully automates injection
- [[19-web-burp-suite]] — forging and replaying injection requests
- [[15-crypto-password-cracking]] — cracking hashes extracted by SQLi
- [[10-shells-and-reverse-shells]] — from a SQLi-written web shell to a system shell
- [[21-owasp-top-10]] — injection in the OWASP ranking
- Room notes: [[../rooms/sql-fundamentals]], [[../rooms/sqlmap-the-basics]]
