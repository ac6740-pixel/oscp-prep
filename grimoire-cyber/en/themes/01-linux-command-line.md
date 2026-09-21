---
title: "Linux — Command-Line Fundamentals"
theme: "Systems / Linux"
level: "Foundational → Intermediate"
language: en
related_rooms:
  - "Linux Fundamentals Part 1"
  - "Linux Fundamentals Part 2"
  - "Linux Fundamentals Part 3"
  - "Linux Shells"
tags: [linux, shell, bash, cli, filesystem, permissions, redirection, grep, find]
updated: 2026-09-20
---

# Linux — Command-Line Fundamentals

> **In one sentence.** Driving a Linux machine with no mouse — keyboard only — is the
> bedrock skill of all cybersecurity: the day you gain access to a target, all you get is
> a terminal. No desktop, no windows.

**Guiding analogy.** The terminal is a ship's engine room. The graphical interface is the
bridge, with its polished dials; the command line sits below it, in the engine room, where
you actually turn the valves. Attackers and defenders both work in the engine room.

---

## 1. Why Linux, and why it's everywhere

Linux is not "one" system: it is a **family** of systems built around the same **kernel**
(the Linux kernel, created by Linus Torvalds in **1991**), itself inspired by UNIX. Each
variant is called a **distribution** (or *distro*).

| Distribution | Typical use | Where you'll meet it |
|---|---|---|
| **Ubuntu / Debian** | Web servers, desktops, labs | The most common; the basis of many targets |
| **Kali / Parrot** | Penetration testing | Your attack machine |
| **CentOS / RHEL / Rocky** | Enterprise servers | Production environments |
| **Alpine** | Docker containers | Microservices, lightweight images |
| **Android** | Phones | A Linux kernel under the hood |

> **Why it matters in security.** Most web servers, network appliances, embedded systems
> and containers run Linux. One in two targets you meet on an engagement is a Linux box.
> Mastering its shell is not optional — it is the terrain.

**Distribution ≠ kernel.** The kernel drives the hardware (CPU, memory, disks, network).
The distribution is the kernel **plus** everything around it: package manager, desktop
environment, utilities, default configuration. Two distros can share a kernel and look
nothing alike on the surface.

---

## 2. Anatomy of the prompt

Before any command, you must be able to **read** the line the terminal shows you. It is
dense with information:

```
tryhackme@linux1:~$
└───┬───┘ └──┬──┘└┬┘│
    │        │    │ └── $ = normal user | # = root (superuser)
    │        │    └──── current directory (~ = home folder /home/tryhackme)
    │        └───────── machine name (hostname)
    └────────────────── logged-in user
```

> **The detail that saves you.** The last character is a danger signal. `$` = you are an
> ordinary user. **`#` = you are root**, one command can destroy everything. Before any
> sensitive command, glance at this character.

The `~` (tilde) is a universal shortcut for the current user's **home folder**
(`/home/<user>`). More on this under paths.

---

## 3. First commands: talking to the machine

### 3.1 `echo` — print text

`echo` sends the text you give it back to the screen (or elsewhere — see redirection).

```bash
echo Hello
# → Hello

echo "Hello Friend!"
# → Hello Friend!
```

> **The quoting trap.** A single word needs no quotes. But as soon as there is **a space
> or a special character**, you need quotes, or the shell splits your text into several
> arguments. `echo Hello Friend` works by luck; `echo Hello; rm file` would run
> `rm file` — the `;` separates two commands.

The two kinds of quotes behave differently:

| Syntax | Behaviour | Example |
|---|---|---|
| `"..."` (double) | Expands variables | `echo "Hello $USER"` → `Hello ablo` |
| `'...'` (single) | **Literal** text, nothing is expanded | `echo 'Hello $USER'` → `Hello $USER` |

### 3.2 `whoami` — who am I?

```bash
whoami
# → tryhackme
```

Returns the current username. Trivial on the surface, **critical in practice**: it is the
first reflex after gaining access to a machine. "Am I a plain user or already root?"
decides everything that follows.

> **Field reflex.** The immediate recon trio after access: `whoami` (who I am), `id` (my
> groups and privileges), `hostname` (where I am).

---

## 4. Navigating the filesystem

The Linux filesystem is a single **tree** starting at the **root**, written `/`. There is
no "C: drive" like on Windows: everything grows from one trunk.

**Analogy.** The filesystem is a building. `/` is the ground-floor lobby. Each following
`/` is a floor or a door. An **absolute path** always starts from the lobby
(`/home/ablo/notes.txt`). A **relative path** starts from wherever you already stand
(`notes.txt` if you are already in the right flat).

### 4.1 `pwd` — where am I?

```bash
pwd
# → /home/ubuntu/Documents
```

`pwd` = *print working directory*. Shows the **absolute path** of the current directory.
Essential when lost: the prompt often shows only the folder name, not its full path.

### 4.2 `ls` — list contents

```bash
ls                # contents of the current directory
ls Pictures       # contents of Pictures without moving there
ls -l             # long format: permissions, owner, size, date
ls -a             # include hidden files (those starting with a .)
ls -la            # both combined — THE reflex
ls -lh            # human-readable sizes (KB, MB, GB) instead of raw bytes
ls -lt            # sorted by modification time (newest first)
ls -lS            # sorted by size (largest first)
ls -R             # recursive: descend into every subfolder
```

> **Hidden files.** On Linux, a file whose name starts with a **dot** (`.`) is hidden by
> default. This is not security — just a convention for tidying config files (`.bashrc`,
> `.ssh/`, `.env`). During an audit, `ls -la` is mandatory: secrets often hide in these
> dotfiles.

Decoding an `ls -l` line — a dense table you must be able to read:

```
-rw-r--r--  1  ablo  staff  4096  Sep 20 10:30  notes.txt
└────┬───┘  │  └─┬─┘ └─┬─┘  └─┬─┘  └────┬────┘   └───┬───┘
     │      │    │     │      │         │           └── name
     │      │    │     │      │         └────────────── modification date
     │      │    │     │      └──────────────────────── size (bytes)
     │      │    │     └─────────────────────────────── owning group
     │      │    └───────────────────────────────────── owning user
     │      └────────────────────────────────────────── number of links
     └───────────────────────────────────────────────── type + permissions
```

The first character gives the **type**: `-` file, `d` directory, `l` symbolic link. The
next nine are permissions (see §7).

### 4.3 `cd` — change directory

```bash
cd Pictures            # enter Pictures (relative path)
cd /home/ablo/Documents # go to a specific location (absolute path)
cd ..                  # up one level (parent directory)
cd ../..               # up two levels
cd ~                   # back to the home folder
cd                     # same: cd with no argument = go home
cd -                   # back to the PREVIOUS directory (toggle)
cd /                   # go to the root
```

| Shortcut | Meaning |
|---|---|
| `.` | The **current** directory |
| `..` | The **parent** directory (above) |
| `~` | The **home** folder (`/home/user`) |
| `-` | The **previous** directory (where I just was) |
| `/` | The system **root** |

> **The `cd -` trick.** Many miss it: `cd -` shuttles between the last two visited
> directories. Extremely handy when juggling `/var/log` and `/etc` during analysis.

### 4.4 `cat` — print a file's contents

`cat` = *concatenate*. Originally built to **glue** files end to end, it is mostly used to
dump a file's contents to the screen.

```bash
cat notes.txt                          # print the file
cat /home/ablo/Documents/todo.txt      # via absolute path, without going there
cat file1 file2                        # both in sequence (original purpose)
cat -n script.sh                       # number the lines
```

> **Security relevance.** `cat` is the number-one looting tool. Cleartext passwords, API
> keys, tokens, CTF flags, configurations: everything reads with `cat`. Classic targets:
> `/etc/passwd`, `.env` files, `~/.ssh/id_rsa`, `~/.bash_history`, web-app config files.

> **Trap.** `cat` on a **binary file** (an image, an executable) spews unreadable
> characters and can scramble your terminal. If it happens, type `reset` then Enter to
> recover. For a binary, use `strings`, `xxd` or `file` instead.

**Useful alternatives to know:**

| Command | Use |
|---|---|
| `less file` | Page-by-page reading (quit with `q`, search with `/`) |
| `head file` | First 10 lines (`head -n 20` for 20) |
| `tail file` | Last 10 lines |
| `tail -f app.log` | Follow a file **in real time** (scrolling logs) |
| `wc -l file` | Count lines |

---

## 5. Searching: `find` and `grep`

This is where Linux pulls ahead. Finding a needle in a haystack of thousands of files
becomes a single command line.

### 5.1 `find` — search files by their attributes

`find` searches for **files** (by name, size, date, permissions…), not their contents.

```bash
find -name passwords.txt          # by exact name, from the current folder
find / -name passwords.txt        # from the root (the whole system)
find -name "*.txt"                # by extension (wildcard * = anything)
find /etc -name "*.conf"          # every .conf under /etc
find / -type f -name "*.log"      # files only (f), not directories
find / -type d -name "backup"     # directories only (d)
find / -size +100M                # files larger than 100 MB
find / -mtime -1                  # modified less than 1 day ago
find / -user ablo                 # owned by user ablo
```

**The wildcard `*`** stands for any run of characters. `*.txt` = "anything ending in
.txt". `report*` = "anything starting with report".

> **The command that wins an engagement.** Hunting for **SUID** files — executables that
> run with their owner's rights, often root — is a classic privilege-escalation move:
>
> ```bash
> find / -perm -4000 -type f 2>/dev/null
> ```
>
> `-perm -4000` = SUID bit set. `2>/dev/null` hides the "permission denied" errors that
> would clutter the output. One misconfigured SUID binary = a direct path to root.

> **Permissions trap.** Without rights, `find /` floods you with `Permission denied`
> lines. Silence them with `2>/dev/null` (see §6 on redirection).

### 5.2 `grep` — search INSIDE file contents

Where `find` looks for files, **`grep` looks for text inside** files. It is arguably the
single most powerful command in the whole arsenal.

```bash
grep "error" app.log                   # lines containing "error"
grep "81.143.211.90" access.log        # every visit from an IP in a log
grep -i "error" app.log                # case-insensitive (error, Error, ERROR)
grep -r "password" /etc/               # recursive: dig through every file in /etc
grep -R "PRETTY_NAME" /etc/            # same (-R also follows symbolic links)
grep -n "TODO" script.py               # show the line number
grep -v "info" app.log                 # INVERT: lines that do NOT contain "info"
grep -c "error" app.log                # count matching lines
grep -w "cat" file                     # whole word (not "concatenate")
grep -E "error|alert|critical" log     # regular expression: one OR the other
grep -A 3 "exception" log              # 3 lines AFTER each match
grep -B 3 "exception" log              # 3 lines BEFORE
grep -C 3 "exception" log              # 3 lines before AND after (context)
```

**Concrete example — spotting an intrusion in a web log:**

```bash
# How many requests did this suspicious IP send?
grep -c "185.243.115.47" access.log

# What exactly did it try?
grep "185.243.115.47" access.log

# Without drowning in images and CSS?
grep "185.243.115.47" access.log | grep -v -E "\.(css|js|png|jpg|ico)"
```

> **Analogy.** `find` is the archivist who locates the right **binder** from its label.
> `grep` is the reader who **opens every page** of every binder to find the exact
> sentence. They are often combined: find the files, then dig inside them.

**The find + grep combo** (via `xargs`, see §8):

```bash
# Search for the word "secret" in every .conf file on the system
find / -name "*.conf" 2>/dev/null | xargs grep -l "secret" 2>/dev/null
```

---

## 6. Shell operators: chaining and redirection

An operator links commands or diverts their streams. This is what turns isolated commands
into real tools.

### 6.1 Chaining

| Operator | Name | Behaviour |
|---|---|---|
| `;` | Sequence | Run A **then** B, no matter what |
| `&&` | Logical AND | Run B **only if** A succeeded |
| `\|\|` | Logical OR | Run B **only if** A failed |
| `&` | Background | Launch A **in the background**, return control at once |

```bash
mkdir project && cd project        # enter project ONLY if its creation succeeds
apt update && apt upgrade          # only upgrade if the update worked
ping -c1 target || echo "offline"  # print "offline" if the ping fails
cp big_file.iso /backup/ &         # copy in the background, terminal free
```

> **Why `&&` over `;`.** With `;`, the second command runs even if the first crashed —
> dangerous. `cd /missing/dir && rm *` deletes **nothing** if the `cd` fails, because
> `&&` blocks. `cd /missing/dir ; rm *` would delete the files of the **current**
> directory — catastrophe. The pro reflex: `&&`.

**Understand the exit code.** Every command returns an **exit code**: `0` = success, any
other number = failure. `&&` and `||` rely on it. Read it with `echo $?` right after a
command.

### 6.2 Stream redirection

Every command has **three streams**:

| Stream | Number | Role |
|---|---|---|
| **stdin** | 0 | Input (what it is fed) |
| **stdout** | 1 | Normal output (the result) |
| **stderr** | 2 | Error output (error messages) |

```bash
echo "hey" > welcome        # OVERWRITE welcome with "hey" (create it if needed)
echo "hello" >> welcome     # APPEND "hello" at the end, without overwriting
command 2> errors.log       # redirect ONLY errors to a file
command > output.txt 2>&1   # redirect output AND errors to the same file
command 2>/dev/null         # throw errors into the "black hole"
command < input.txt         # feed the command with a file's contents
```

> **`>` vs `>>`: the one-character difference that costs dearly.** `>` **overwrites** all
> existing content. `>>` **appends** at the end. Mix them up on an important config file
> and you have emptied it. Mnemonic: two chevrons = twice as careful, we append.

**`/dev/null`, the black hole.** A special file that swallows everything sent to it and
keeps nothing. `2>/dev/null` = "silence the error messages".

### 6.3 The pipe `|` — the most important of all

The **pipe** `|` takes the **output** of one command and feeds it **as input** to the
next. It is the heart of the UNIX philosophy: small, simple tools, chained, accomplish
complex tasks.

```bash
cat access.log | grep "404" | wc -l        # how many 404 errors in the log?
ls -la | grep ".conf"                       # list only .conf files
cat /etc/passwd | cut -d: -f1               # extract just the usernames
history | grep "ssh"                        # find my past ssh commands
ps aux | grep nginx                         # running nginx processes
cat access.log | sort | uniq -c | sort -rn  # count and rank identical lines
```

**Analogy.** The pipe is an assembly line. The first machine outputs a rough part, the
second sands it, the third paints it. Each `|` hands the product to the next worker.
`cat log | grep error | wc -l` = "output the log → keep only errors → count them".

---

## 7. Permissions: Linux's security model

Every file has an **owner**, a **group**, and three levels of permissions. This is the
cornerstone of system security.

### 7.1 Reading permissions

```
-rwxr-xr--
│└┬┘└┬┘└┬┘
│ │  │  └── OTHERS (everyone) : r-- = read only
│ │  └───── GROUP : r-x = read + execute
│ └──────── OWNER : rwx = read + write + execute
└────────── type : - file, d directory, l link
```

Three permissions, three targets:

| Letter | On a file | On a directory |
|---|---|---|
| **r** (read) | Read the contents | List the files (`ls`) |
| **w** (write) | Modify the contents | Create/delete files inside |
| **x** (execute) | Run the file | **Enter** the directory (`cd`) |

> **Classic trap.** On a **directory**, `x` does not mean "execute" but "traverse".
> Without `x` on a directory, you cannot enter it even with `r`. An endless source of
> beginner errors.

### 7.2 Octal notation

Permissions also express as numbers, heavily used with `chmod`:

| Digit | Binary | Permissions | |
|---|---|---|---|
| 7 | 111 | rwx | read + write + execute |
| 6 | 110 | rw- | read + write |
| 5 | 101 | r-x | read + execute |
| 4 | 100 | r-- | read only |
| 0 | 000 | --- | none |

Each digit = owner, group, others. `chmod 755 script.sh` = `rwxr-xr-x` (owner can do
everything, others read and execute).

### 7.3 Changing owners and permissions

```bash
chmod +x script.sh          # make executable
chmod 600 ~/.ssh/id_rsa      # private key: readable/writable by the owner only
chmod 755 script.sh          # rwx owner, r-x for others
chmod -R 644 /var/www/       # recursive over a whole tree
chown ablo file              # change the owner
chown ablo:staff file        # change owner AND group
sudo chown -R www-data /var/www/  # recursive, as root
```

> **Security relevance — the two bits that win a pentest.**
> - **SUID (4000)**: an executable that runs with its **owner's** rights, not the
>   launcher's. If a root-owned binary has SUID and can be abused, you become root. Hunt:
>   `find / -perm -4000 -type f 2>/dev/null`.
> - **SGID (2000)**: same with the **group's** rights.
>
> A permission of `rws` (instead of `rwx`) reveals a SUID. It is the first thing an
> attacker enumerates after access.

### 7.4 `sudo` — privileged execution

```bash
sudo command            # run a command as root
sudo -l                 # LIST what I am allowed to run via sudo
sudo -u ablo command    # run as another user
sudo su                 # become root (interactive shell)
```

> **`sudo -l`: the first post-access reflex.** It reveals exactly which commands the
> current user can run as root. A single misconfigured line in `/etc/sudoers` (say, `sudo`
> allowed on an editor or an interpreter) often opens the door to root. Cross-reference
> with **GTFOBins**.

---

## 8. Text-processing utilities to know

The shell shines through its small specialised tools, chained with the pipe.

| Command | Role | Example |
|---|---|---|
| `wc` | Count | `wc -l file` (lines), `wc -w` (words) |
| `sort` | Sort | `sort file`, `sort -n` (numeric), `sort -r` (reverse) |
| `uniq` | Deduplicate (adjacent lines) | `sort f \| uniq -c` (count occurrences) |
| `cut` | Slice into columns | `cut -d: -f1 /etc/passwd` (1st field, `:` separator) |
| `tr` | Replace characters | `tr 'a-z' 'A-Z'` (uppercase) |
| `sed` | Stream editor | `sed 's/old/new/g'` (replace) |
| `awk` | Column processing | `awk '{print $1}'` (print the 1st column) |
| `xargs` | Pass a list as arguments | `find ... \| xargs grep pattern` |
| `tee` | Write to screen AND file | `command \| tee output.txt` |

**Advanced example — top 10 IPs in a web log:**

```bash
cat access.log | awk '{print $1}' | sort | uniq -c | sort -rn | head -10
#     ↑              ↑                ↑        ↑          ↑          ↑
#   the log      1st column (IP)    sort    count      rank      top 10
```

This single line captures the power of the shell: five simple tools chained answer a real
analysis question in a fraction of a second.

---

## 9. Help and documentation

You do not memorise everything — you know **where to look**.

```bash
man ls          # full manual of a command (quit: q, search: /)
ls --help       # quick help (option summary)
whatis grep     # one-line description
apropos network # find commands related to a keyword
which python3   # where the executable lives
type cd         # nature of a command (shell built-in? alias? binary?)
```

> **Pro reflex.** Facing an unknown command in a write-up or a script, `man` then
> `--help` **before** running it blind — especially if it touches files.

---

## 10. Traps to remember

1. **`$` vs `#`** in the prompt: `#` = you are root, a mistake becomes irreversible.
2. **`>` overwrites, `>>` appends.** Mixing them up destroys a file.
3. **`;` vs `&&`**: `;` runs the next command even after a failure; `&&` stops. Always
   prefer `&&` for risky chains.
4. **`x` on a directory = traverse**, not execute. Without it, `cd` is refused.
5. **`rm` has no recycle bin.** No recovery. `rm -rf /` (or a variant via an empty
   variable `rm -rf $EMPTY/`) can wipe an entire system. Think before Enter.
6. **Case matters.** `File.txt` and `file.txt` are two different files.
7. **Spaces in names** break commands: `cat My File` looks for two files. Use quotes or
   escaping: `cat "My File"` or `cat My\ File`.
8. **`2>/dev/null`** does not erase errors, it hides them. Useful for readability,
   dangerous when debugging: you sometimes mask the most important clue.

---

## 11. Key takeaways — the essentials in ten commands

| Command | What it does |
|---|---|
| `pwd` | Where am I? |
| `ls -la` | What's in this folder (everything, even hidden)? |
| `cd` | Move around |
| `cat` / `less` | Read a file |
| `find` | Locate a file |
| `grep` | Search text inside files |
| `chmod` / `chown` | Change permissions / owner |
| `sudo -l` | What can I do as root? |
| `whoami` / `id` | Who am I, what privileges? |
| `\|` (pipe) | Chain tools |

---

## 12. Think like an operator

Every command in this chapter has two faces. The administrator uses it to run their
machine; the attacker uses it to turn the machine against itself. Read the list again with
that eye:

| "Normal" action | Offensive / defensive reading |
|---|---|
| `whoami` / `id` | Immediately gauge my privilege level after a breach |
| `ls -la` | Flush out the dotfiles (`.ssh`, `.env`, `.bash_history`) the owner thought invisible |
| `cat /etc/passwd` | Enumerate every account on the box — the target list |
| `find / -perm -4000` | Find the misconfigured SUID binary that leads to root |
| `sudo -l` | Read the map of privileges left to me by mistake |
| `grep -r "password" /` | Harvest cleartext secrets across the whole disk |
| `history` / `cat ~/.bash_history` | Re-read what the admin typed — often a password passed as an argument |
| `>` `>>` | Write into a config file, an `authorized_keys`, a cron — that is persistence |

> **The reflex.** Facing any mechanism — a command, a permission, a service, a form field
> — always ask the operator's two questions: **"what does this reveal to me?"** and
> **"how do I subvert it?"**. The defender asks the same, in reverse: "what does this
> reveal about me, and how do I block the subversion?". A tool is never neutral; intent
> decides.

## 13. Disobey

Security is the art of doing what the system did not plan for. The stated rule is almost
always a **suggestion**, not a wall — and the operator's job is to find where the
suggestion is not actually enforced.

- **You are told "hidden file".** A leading `.` *hides* nothing: `ls -a` reveals it. The
  "discretion" was only a display convention — disobey, look.
- **You are told "permission denied".** `find /` throws `Permission denied` at you: the
  system announces a limit. But `2>/dev/null` does not remove the limit, it removes the
  *noise* — and behind it, a single file readable by mistake is enough.
- **You are told "this field only accepts digits".** That is **client-side** validation,
  drawn for the obedient user. The server receives whatever you want: intercept the
  request, send letters, send `' OR 1=1--`. The real control lives somewhere other than
  where you were shown it (see [[17-web-javascript]] and [[18-web-sql-injection]]).
- **You are told "the button is greyed out".** Greyed out on the surface ≠ disabled
  underneath. The function still exists in the code; you call it directly.

> **Principle.** Every constraint shown to the user — an enforced format, an inactive
> button, a forbidding message, a "hidden" file — is a **designer's assumption** about
> your behaviour. The operator tests the assumption systematically. Nine times out of ten
> it holds. The tenth is a vulnerability. That is the *whole* job.

---

## See also

- [[02-linux-users-processes]] — users, processes, services, `systemctl`
- [[10-shells-and-reverse-shells]] — getting and stabilising a shell on a target
- [[03-linux-privilege-escalation]] — SUID, sudo, GTFOBins, cron jobs
- Room note: [[../rooms/linux-fundamentals-part-1]]

> **Going further.** Shell mastery is not read, it is practised. Open a terminal, reproduce
> every command in this chapter, break things in a disposable virtual machine. On a real
> engagement, these moves must be automatic.
