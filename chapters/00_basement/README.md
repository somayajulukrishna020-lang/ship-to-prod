**Chapter 00 – The basement: Linux, networking, YAML**
======================================================

*Every later chapter runs on these three things. Docker images are Linux, Kubernetes is networking, and CI, Kubernetes and Helm are all configured in YAML. Learn them once here and nothing later looks like magic.*

> **The story.** At 09:14 the trade P&L service on the Dalal Desk server stops answering, one minute before market open. Your lead asks three questions: *Is the process running? Is the port open? Did someone change the config?* This chapter gives you the commands to answer all three in under a minute.

---

# 1. Linux: the shell

## The naive way
You SSH into the server and click around with a file manager, or you restart the whole machine "to be safe".

## Why it fails
A restart wipes the evidence (what was running, which process held the port, the last log lines), and it takes down every other service on that box too.

## The better way: look, then act

| Question | Command | What it tells you |
|---|---|---|
| Where am I, what's here? | `pwd`, `ls -la` | The current folder, and its files with permissions |
| What's in this file? | `cat`, `less`, `head -n 50`, `tail -f app.log` | `tail -f` follows a log live |
| Find text in files | `grep -rn "ERROR" logs/` | The file and line number of every match |
| Is my process alive? | `ps aux \| grep uvicorn` | The process id (PID), its CPU and memory |
| What's eating the machine? | `top` or `htop` | Live CPU and memory use per process |
| Disk full? | `df -h`, `du -sh *` | A full disk is a classic silent killer |
| Stop a process | `kill <PID>` (polite), `kill -9 <PID>` (forced) | Try the polite one first so it can finish its work |
| Environment variables | `env`, `echo $DATABASE_URL`, `export X=1` | Chapter 08 builds on this |

**Permissions** in `ls -la` look like `-rwxr-x---`: owner, group, others, each with read, write and execute. `chmod 600 secret.key` means only the owner can read or write it. Chapter 06 runs containers as a **non-root user** for the same reason.

**Pipes** chain small tools: `cat app.log | grep ERROR | wc -l` counts the error lines. That's the Unix idea: small tools, joined up.

---

# 2. Networking: how a request travels

When a client calls `https://pnl.dalaldesk.in/positions`:

1. **DNS** turns `pnl.dalaldesk.in` into an IP address, like a phone book.
2. **TCP** opens a connection to that IP on **port 443**. A port is a door number on the machine.
3. **TLS** encrypts the connection and proves that the server is who it claims to be (the certificate).
4. **HTTP** sends the request: method `GET`, path `/positions`, headers, an optional body.
5. The server replies with a **status code** and a body.

| Status | Meaning | Who's at fault |
|---|---|---|
| 200, 201 | OK, created | – |
| 301, 302 | Redirect | – |
| 400, 422 | Bad request, invalid data | The client |
| 401, 403 | Not logged in, not allowed | The client |
| 404 | Not found | Usually the client |
| 429 | Too many requests (rate limit) | The client, slow down |
| 500 | Server crashed | Us |
| 502, 503, 504 | Gateway or upstream is down or slow | Us, or something in front of us |

**Debug commands:** `curl -v https://...` shows every step above. `ss -tlnp` (or `netstat -tlnp`) shows which process listens on which port. `nslookup` or `dig` checks DNS. `ping` checks basic reachability.

**`localhost` vs `0.0.0.0`:** a server bound to `127.0.0.1` only accepts connections from the same machine. Inside a container you must bind to `0.0.0.0`, or nothing outside can reach it. This is the number one "my Docker app doesn't respond" bug in chapter 06.

---

# 3. YAML: the language of config

CI pipelines, Kubernetes, Helm, Docker Compose and Prefect are all YAML.

```yaml
service: trade-pnl          # key: value
replicas: 3                 # a number
debug: false                # a boolean
ports:                      # a list
  - 8000
  - 9090
database:                   # a nested map
  host: db.internal
  port: 5432
```

## The traps (interview favourites)
- **Indentation is the structure.** Spaces only, never tabs. Two spaces is the convention.
- **The Norway problem:** in older YAML, `country: NO` is read as `false`. Quote strings that look like booleans: `"NO"`, `"yes"`, `"on"`.
- **Version numbers:** `version: 3.10` becomes the number `3.1`. Write `"3.10"`. GitHub Actions users hit this with Python versions all the time.
- **Validate before you push:** `python -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" file.yaml`, or a linter like `yamllint`.

---

# Prod checks added
- You can find the process, the port and the last 100 log lines without restarting anything.
- Servers inside containers bind to `0.0.0.0`.
- YAML strings that look like numbers or booleans are quoted.

# Exercises
1. Start `python3 -m http.server 8000` in one terminal. In another, find its PID with `ps` and confirm the port with `ss -tlnp`. Then stop it with `kill`.
2. Run `curl -v https://www.nseindia.com -o /dev/null` and point out the DNS, TLS and HTTP steps in the output.
3. Write a YAML file for the P&L service with a name, 3 replicas, two ports and a database block. Load it in Python and print `replicas + 1`.
4. Put `python: 3.10` in a YAML file, load it, and explain what you see.

# Interview questions
1. **A service returns 502. Where do you look first?**
   502 means the gateway or proxy in front couldn't get a valid answer from our app. Check whether the app process is up, whether it listens on the right host and port, and its logs. Then check the proxy logs.
2. **What happens when you type a URL into a browser?**
   DNS lookup, TCP connect, TLS handshake, HTTP request, server work, response, rendering. Go one level deeper on whichever step they ask about.
3. **Difference between `kill` and `kill -9`?**
   `kill` sends SIGTERM, which lets the process clean up (finish requests, close database connections). `kill -9` sends SIGKILL, which stops it instantly with no cleanup. Kubernetes sends SIGTERM first, then SIGKILL after a grace period (chapter 09).
4. **Why must a server in a container bind to 0.0.0.0?**
   `127.0.0.1` inside a container is the container's own loopback, so traffic from outside the container never reaches it.
