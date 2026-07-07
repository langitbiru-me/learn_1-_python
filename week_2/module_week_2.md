# 🌐 Week 2: Internet, Servers, Linux & Databases
### Top 1% Backend Developer Roadmap — Phase 1 (Weeks 3–6)

> **Philosophy:** Build before you learn. Every section ends with hands-on exercises — not passive reading.  
> Stop memorizing. Start building.

---

## 📋 Table of Contents

1. [Overview & Goals](#1-overview--goals)
2. [How the Internet Actually Works](#2-how-the-internet-actually-works)
3. [Build a Raw HTTP Server](#3-build-a-raw-http-server)
4. [Linux & Command Line Fluency](#4-linux--command-line-fluency)
5. [Databases — SQL Fundamentals (PostgreSQL)](#5-databases--sql-fundamentals-postgresql)
6. [Git — Beyond the Basics](#6-git--beyond-the-basics)
7. [Mini Projects](#7-mini-projects)
8. [Week 2 Checklist](#8-week-2-checklist)

---

## 1. Overview & Goals

### What You Will Build This Week

By the end of Week 2, you will have built:

- A **raw HTTP server in Python** (no framework — using `socket` module)
- A **URL shortener** with PostgreSQL backend and redirect tracking
- A working **Git workflow** with branching and rebasing

### What to SKIP (don't waste time on):

| ❌ SKIP | ✅ DO INSTEAD |
|---------|-------------|
| Installing Express/FastAPI right away | Understand what frameworks are hiding first |
| Using Docker yet | Deploy manually on a $5 VPS (or local Linux) |
| Learning Kubernetes | You don't need it — focus on fundamentals |
| GraphQL | Master REST and raw HTTP first |
| Every Linux command ever | Learn the 20 commands you'll use 90% of the time |

### Time Budget (Weeks 3–6)

| Topic | Time |
|-------|------|
| How the Internet Works | 3 hours |
| Build a Raw HTTP Server | 6 hours |
| Linux + Command Line | 5 hours |
| SQL Fundamentals (PostgreSQL) | 10 hours |
| Git beyond basics | 3 hours |
| Phase 1 Project (URL Shortener) | 8 hours |
| **Total** | **~35 hours** |

---

## 2. How the Internet Actually Works

> **Goal:** Open Postman, hit real APIs, read the headers. Not theory.

### 2.1 The Big Picture — Request/Response Cycle

When you type `https://google.com` in a browser, here's what actually happens:

```
Browser                    DNS Server           Google's Server
  |                            |                      |
  |-- "What's the IP of       |                      |
  |    google.com?" --------> |                      |
  |                            |                      |
  |<-- "142.250.x.x" -------- |                      |
  |                            |                      |
  |-- TCP SYN ---------------------------------------->|
  |<-- TCP SYN-ACK ----------------------------------------|
  |-- TCP ACK ---------------------------------------->|
  |   (3-way handshake complete)                       |
  |                            |                      |
  |-- TLS ClientHello -------------------------------->|
  |<-- TLS ServerHello (certificate) -----------------|
  |-- TLS Finished ---------------------------------->|
  |   (TLS handshake complete — now encrypted)         |
  |                            |                      |
  |-- GET / HTTP/1.1 --------------------------------->|
  |<-- HTTP/1.1 200 OK (HTML) -----------------------|
```

### 2.2 TCP/IP — The Foundation

**IP (Internet Protocol):** Addressing — how packets know where to go.

```
IP Address: 192.168.1.100
             ↑   ↑  ↑  ↑
             Network | Host
```

**TCP (Transmission Control Protocol):** Reliable, ordered delivery.

```python
# TCP guarantees:
# 1. Packets arrive (retransmit if lost)
# 2. Packets arrive IN ORDER
# 3. No duplicate data

# The 3-way handshake:
# Client → Server: SYN (I want to connect)
# Server → Client: SYN-ACK (OK, I'm ready)
# Client → Server: ACK (Great, let's talk)
```

**UDP (User Datagram Protocol):** Fast, but no guarantees.
- Use UDP when: video streaming, games, DNS queries, VoIP
- Use TCP when: file transfer, email, web requests, databases

### 2.3 DNS — The Internet's Phone Book

DNS translates human-readable names to IP addresses.

```bash
# Try this RIGHT NOW
nslookup google.com
dig google.com

# See the full DNS resolution chain
dig google.com +trace

# You'll see:
# Root nameservers → .com nameservers → google.com nameservers → IP
```

**DNS Record Types:**

| Record | Purpose | Example |
|--------|---------|---------|
| `A` | Domain → IPv4 address | `google.com → 142.250.4.46` |
| `AAAA` | Domain → IPv6 address | `google.com → 2607:f8b0::200e` |
| `CNAME` | Alias to another domain | `www.google.com → google.com` |
| `MX` | Mail server | `google.com → aspmx.l.google.com` |
| `TXT` | Text info (SPF, DKIM) | `"v=spf1 include:..."` |
| `NS` | Nameserver for domain | `google.com → ns1.google.com` |

```bash
# Check specific DNS records
dig google.com A
dig google.com MX
dig google.com TXT

# Check nameservers
dig google.com NS
```

### 2.4 HTTP/HTTPS — The Language of the Web

**HTTP (HyperText Transfer Protocol)** is a text-based request/response protocol.

#### HTTP Request Structure

```http
GET /api/users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer eyJhbGci...
Content-Type: application/json
User-Agent: Mozilla/5.0
```

```
METHOD  PATH               PROTOCOL VERSION
  ↓       ↓                    ↓
GET /api/users/42 HTTP/1.1
Headers follow (key: value pairs)
[blank line]
Body (only for POST, PUT, PATCH)
```

#### HTTP Response Structure

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 87
X-Request-ID: abc-123

{"id": 42, "name": "Alice", "email": "alice@example.com", "role": "admin"}
```

#### HTTP Methods — What They Mean

| Method | Meaning | Body? | Idempotent? |
|--------|---------|-------|------------|
| `GET` | Read a resource | No | Yes |
| `POST` | Create a new resource | Yes | No |
| `PUT` | Replace a resource | Yes | Yes |
| `PATCH` | Partially update a resource | Yes | No |
| `DELETE` | Remove a resource | No | Yes |

> 💡 **Idempotent** = calling it 100 times has the same effect as calling it once.

#### HTTP Status Codes — The Most Important Ones

```
2xx — Success
  200 OK              — request succeeded
  201 Created         — resource created (respond after POST)
  204 No Content      — success, nothing to return (DELETE)

3xx — Redirection
  301 Moved Permanently — URL changed forever
  302 Found             — temporary redirect
  304 Not Modified      — client cache is still valid

4xx — Client Error
  400 Bad Request       — malformed request
  401 Unauthorized      — not authenticated
  403 Forbidden         — authenticated but no permission
  404 Not Found         — resource doesn't exist
  409 Conflict          — conflict with current state
  422 Unprocessable     — validation failed
  429 Too Many Requests — rate limited

5xx — Server Error
  500 Internal Server Error — something broke server-side
  502 Bad Gateway           — upstream server failed
  503 Service Unavailable   — server overloaded or down
```

### 2.5 HTTPS — HTTP + TLS

```
HTTP:  Data travels as PLAIN TEXT → anyone can read it
HTTPS: Data is ENCRYPTED via TLS → only sender/receiver can read
```

**TLS Handshake (simplified):**

1. Client sends supported cipher suites
2. Server sends certificate (proves identity)
3. Client verifies certificate against CA (Certificate Authority)
4. They agree on encryption keys using asymmetric crypto
5. All further communication uses symmetric encryption (fast)

```bash
# Inspect a TLS certificate
openssl s_client -connect google.com:443 -showcerts

# Use curl to see headers and TLS details
curl -v https://google.com 2>&1 | head -50
```

### 2.6 Hands-On: Read Real HTTP

```bash
# See EXACTLY what HTTP looks like — open a raw connection
# to httpbin.org (a tool for testing HTTP)

# Basic GET request — see all headers
curl -v https://httpbin.org/get

# POST with JSON body
curl -v -X POST \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "role": "admin"}' \
  https://httpbin.org/post

# Follow redirects step by step
curl -v -L https://httpbin.org/redirect/3

# Inspect response headers only
curl -I https://google.com

# Set custom headers and see what the server receives
curl https://httpbin.org/headers \
  -H "X-My-Header: hello" \
  -H "Authorization: Bearer mytoken123"
```

```python
# Do the same with Python's standard library — no pip install!
import urllib.request
import json

# Make a GET request
url = "https://httpbin.org/get"
with urllib.request.urlopen(url) as response:
    status = response.status          # 200
    headers = dict(response.headers)  # all response headers
    body = response.read().decode()   # raw body as string
    data = json.loads(body)           # parse JSON

print(f"Status: {status}")
print(f"Content-Type: {headers.get('Content-Type')}")
print(f"Origin IP: {data['origin']}")

# POST request
post_data = json.dumps({"name": "Alice"}).encode()
req = urllib.request.Request(
    "https://httpbin.org/post",
    data=post_data,
    headers={"Content-Type": "application/json"},
    method="POST"
)
with urllib.request.urlopen(req) as response:
    result = json.loads(response.read().decode())
    print(f"Sent: {result['json']}")
```

> 🔥 **Exercise:** Use Postman (or `curl`) to call `https://api.github.com/users/torvalds` — read every header in the response. What does `X-RateLimit-Remaining` tell you?

---

## 3. Build a Raw HTTP Server

> **Goal:** No Express, no FastAPI. Use raw sockets or the standard library.  
> Understand what frameworks are hiding from you.

### 3.1 How Servers Work Under the Hood

```
Client                      Your Server
  |                              |
  |-- TCP connect (port 8080) -->|  ← server is listening on a socket
  |                              |
  |-- "GET / HTTP/1.1\r\n..." -->|  ← raw bytes over the wire
  |                              |
  |<-- "HTTP/1.1 200 OK\r\n..."--|  ← server sends raw bytes back
  |                              |
  |-- TCP close ---------------->|
```

### 3.2 Your First Raw Socket Server

```python
# raw_server_v1.py — the absolute minimum HTTP server
import socket

# 1. Create a socket (TCP, IPv4)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Allow reuse of the port immediately after restart
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 3. Bind to an address and port
server.bind(("0.0.0.0", 8080))

# 4. Start listening (max 5 queued connections)
server.listen(5)
print("Server listening on http://localhost:8080")

while True:
    # 5. Accept a connection (blocks until client connects)
    client_socket, client_address = server.accept()
    print(f"Connection from {client_address}")

    # 6. Receive the HTTP request (raw bytes)
    request_data = client_socket.recv(4096).decode("utf-8")
    print(f"Request:\n{request_data}")

    # 7. Send an HTTP response (raw bytes)
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html\r\n"
        "Connection: close\r\n"
        "\r\n"
        "<html><body><h1>Hello from raw socket!</h1></body></html>"
    )
    client_socket.sendall(response.encode("utf-8"))

    # 8. Close the connection
    client_socket.close()
```

```bash
# Run it
python3 raw_server_v1.py

# Test it in another terminal
curl http://localhost:8080
# OR open http://localhost:8080 in your browser
```

### 3.3 Parse the HTTP Request

```python
# http_parser.py — understand the request structure
def parse_request(raw_request: str) -> dict:
    """
    Parse a raw HTTP request string into structured data.
    
    Returns:
        dict with keys: method, path, version, headers, body
    """
    lines = raw_request.split("\r\n")
    
    # First line: "GET /path HTTP/1.1"
    request_line = lines[0]
    parts = request_line.split(" ")
    
    if len(parts) < 3:
        return {"error": "Invalid request line"}
    
    method = parts[0]           # GET, POST, etc.
    path = parts[1]             # /api/users, /, etc.
    version = parts[2]          # HTTP/1.1
    
    # Parse query string from path
    query_params = {}
    if "?" in path:
        path, query_string = path.split("?", 1)
        for param in query_string.split("&"):
            if "=" in param:
                key, value = param.split("=", 1)
                query_params[key] = value
    
    # Parse headers (lines after the first, until blank line)
    headers = {}
    body_start = 0
    for i, line in enumerate(lines[1:], 1):
        if line == "":          # blank line = headers done
            body_start = i + 1
            break
        if ":" in line:
            key, value = line.split(":", 1)
            headers[key.strip().lower()] = value.strip()
    
    # Body is everything after the blank line
    body = "\r\n".join(lines[body_start:]) if body_start else ""
    
    return {
        "method": method,
        "path": path,
        "query": query_params,
        "version": version,
        "headers": headers,
        "body": body,
    }


# Test it
sample_request = (
    "POST /api/users?role=admin HTTP/1.1\r\n"
    "Host: localhost:8080\r\n"
    "Content-Type: application/json\r\n"
    "Content-Length: 27\r\n"
    "\r\n"
    '{"name": "Alice", "age": 25}'
)

parsed = parse_request(sample_request)
print(f"Method: {parsed['method']}")      # POST
print(f"Path: {parsed['path']}")          # /api/users
print(f"Query: {parsed['query']}")        # {'role': 'admin'}
print(f"Body: {parsed['body']}")          # {"name": "Alice", "age": 25}
```

### 3.4 Build an HTTP Response Helper

```python
# http_response.py — build responses properly
import json

def build_response(
    status_code: int,
    body: str,
    content_type: str = "application/json",
    extra_headers: dict = None
) -> bytes:
    """Build a proper HTTP/1.1 response."""
    
    STATUS_MESSAGES = {
        200: "OK",
        201: "Created",
        204: "No Content",
        301: "Moved Permanently",
        302: "Found",
        400: "Bad Request",
        401: "Unauthorized",
        403: "Forbidden",
        404: "Not Found",
        405: "Method Not Allowed",
        500: "Internal Server Error",
    }
    
    status_text = STATUS_MESSAGES.get(status_code, "Unknown")
    body_bytes = body.encode("utf-8")
    
    headers = {
        "Content-Type": content_type,
        "Content-Length": str(len(body_bytes)),
        "Connection": "close",
        "Server": "MyRawServer/1.0",
    }
    
    if extra_headers:
        headers.update(extra_headers)
    
    # Build response
    response_line = f"HTTP/1.1 {status_code} {status_text}\r\n"
    header_lines = "".join(f"{k}: {v}\r\n" for k, v in headers.items())
    
    response = (response_line + header_lines + "\r\n").encode("utf-8") + body_bytes
    return response


def json_response(data: dict, status_code: int = 200) -> bytes:
    """Shortcut for JSON responses."""
    return build_response(
        status_code,
        json.dumps(data),
        content_type="application/json"
    )


def html_response(html: str, status_code: int = 200) -> bytes:
    """Shortcut for HTML responses."""
    return build_response(status_code, html, content_type="text/html")


def redirect_response(location: str, permanent: bool = False) -> bytes:
    """Build a redirect response."""
    status = 301 if permanent else 302
    return build_response(
        status,
        "",
        extra_headers={"Location": location}
    )
```

### 3.5 Full HTTP Server with Routing

```python
# server.py — a complete HTTP server with routing
import socket
import json
import threading
from urllib.parse import unquote_plus
from http_parser import parse_request
from http_response import json_response, html_response, redirect_response, build_response

# Simple in-memory "database"
URLS_DB = {}       # short_code -> long_url
CLICKS_DB = {}     # short_code -> click count

# ─── Route Handlers ──────────────────────────────────────────────

def handle_home(request: dict) -> bytes:
    """GET / — homepage"""
    html = """
    <!DOCTYPE html>
    <html>
    <head><title>URL Shortener</title></head>
    <body>
        <h1>🔗 URL Shortener</h1>
        <form action="/shorten" method="POST">
            <input type="text" name="url" placeholder="Enter URL" />
            <button type="submit">Shorten</button>
        </form>
    </body>
    </html>
    """
    return html_response(html)


def handle_shorten(request: dict) -> bytes:
    """POST /shorten — create short URL"""
    import hashlib
    
    if request["method"] != "POST":
        return build_response(405, '{"error": "Method not allowed"}')
    
    # Parse body (could be JSON or form data)
    body = request["body"]
    long_url = None
    
    if request["headers"].get("content-type") == "application/json":
        try:
            data = json.loads(body)
            long_url = data.get("url")
        except json.JSONDecodeError:
            return json_response({"error": "Invalid JSON"}, 400)
    else:
        # form-encoded: url=https%3A%2F%2Fgoogle.com
        for part in body.split("&"):
            if part.startswith("url="):
                long_url = unquote_plus(part[4:])
                break
    
    if not long_url:
        return json_response({"error": "Missing 'url' field"}, 400)
    
    # Generate short code (first 8 chars of MD5 hash)
    short_code = hashlib.md5(long_url.encode()).hexdigest()[:8]
    URLS_DB[short_code] = long_url
    CLICKS_DB[short_code] = 0
    
    return json_response({
        "short_code": short_code,
        "short_url": f"http://localhost:8080/r/{short_code}",
        "long_url": long_url,
    }, 201)


def handle_redirect(request: dict, short_code: str) -> bytes:
    """GET /r/<code> — redirect to long URL"""
    long_url = URLS_DB.get(short_code)
    if not long_url:
        return json_response({"error": "Short URL not found"}, 404)
    
    CLICKS_DB[short_code] = CLICKS_DB.get(short_code, 0) + 1
    return redirect_response(long_url)


def handle_stats(request: dict, short_code: str) -> bytes:
    """GET /stats/<code> — view click stats"""
    if short_code not in URLS_DB:
        return json_response({"error": "Not found"}, 404)
    
    return json_response({
        "short_code": short_code,
        "long_url": URLS_DB[short_code],
        "clicks": CLICKS_DB.get(short_code, 0),
    })


def handle_list(request: dict) -> bytes:
    """GET /urls — list all URLs"""
    urls = [
        {
            "short_code": code,
            "long_url": url,
            "clicks": CLICKS_DB.get(code, 0),
        }
        for code, url in URLS_DB.items()
    ]
    return json_response({"urls": urls, "total": len(urls)})


# ─── Router ──────────────────────────────────────────────────────

def route(request: dict) -> bytes:
    """Match request to handler."""
    method = request["method"]
    path = request["path"]
    
    # Exact routes
    if path == "/" and method == "GET":
        return handle_home(request)
    
    if path == "/shorten" and method == "POST":
        return handle_shorten(request)
    
    if path == "/urls" and method == "GET":
        return handle_list(request)
    
    # Dynamic routes
    if path.startswith("/r/"):
        short_code = path[3:]
        return handle_redirect(request, short_code)
    
    if path.startswith("/stats/"):
        short_code = path[7:]
        return handle_stats(request, short_code)
    
    # 404 fallback
    return json_response({"error": f"Route not found: {method} {path}"}, 404)


# ─── Request Handler ─────────────────────────────────────────────

def handle_client(client_socket: socket.socket, client_address):
    """Handle a single client connection in its own thread."""
    try:
        raw_request = client_socket.recv(8192).decode("utf-8", errors="replace")
        if not raw_request:
            return
        
        request = parse_request(raw_request)
        print(f"[{client_address[0]}] {request.get('method')} {request.get('path')}")
        
        response = route(request)
        client_socket.sendall(response)
    except Exception as e:
        error_response = json_response({"error": str(e)}, 500)
        try:
            client_socket.sendall(error_response)
        except:
            pass
    finally:
        client_socket.close()


# ─── Main Server Loop ────────────────────────────────────────────

def run_server(host: str = "0.0.0.0", port: int = 8080):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(100)
    
    print(f"🚀 Server running on http://localhost:{port}")
    print("  Routes:")
    print("    GET  /          → Homepage")
    print("    POST /shorten   → Create short URL")
    print("    GET  /urls      → List all URLs")
    print("    GET  /r/<code>  → Redirect")
    print("    GET  /stats/<code> → View stats")
    
    while True:
        client_socket, client_address = server.accept()
        # Handle each connection in a separate thread
        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address),
            daemon=True
        )
        thread.start()


if __name__ == "__main__":
    run_server()
```

```bash
# Test your server
python3 server.py

# In another terminal:

# Shorten a URL
curl -X POST http://localhost:8080/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/torvalds/linux"}'

# Use the returned short_code to redirect
curl -L http://localhost:8080/r/abc12345

# Check stats
curl http://localhost:8080/stats/abc12345

# List all URLs
curl http://localhost:8080/urls
```

### 3.6 What Frameworks Actually Do

Now that you've built it by hand, here's what FastAPI/Express abstracts:

| What You Built Manually | What Frameworks Provide |
|------------------------|------------------------|
| `socket.bind()` + `socket.listen()` | Server startup (`uvicorn`, `express()`) |
| `recv(4096)` + manual parsing | Automatic request parsing |
| `if path == "/shorten"` | Decorators: `@app.post("/shorten")` |
| Manual thread per connection | Async event loop (asyncio, libuv) |
| `json.dumps()` + headers | Auto JSON serialization |
| Manual error handling | Middleware + exception handlers |
| No validation | Pydantic, Joi, Zod schema validation |

> 🔑 **Key Insight:** Frameworks don't do magic — they do exactly what you did, but faster, safer, and more completely. Now you know what's happening underneath.

---

## 4. Linux & Command Line Fluency

> **Goal:** You will live in the terminal. Learn it now.

### 4.1 Why Linux Matters for Backend

- All production servers run Linux
- You deploy via SSH — no GUI
- Understanding permissions, processes, and logs is non-negotiable
- The command line is 10x faster than a GUI once you know it

### 4.2 Filesystem Navigation

```bash
# Where am I?
pwd             # Print Working Directory
                # Output: /home/alice

# What's here?
ls              # list files
ls -la          # list ALL files (including hidden), long format
ls -lh          # human-readable file sizes
ls -lt          # sort by modification time (newest first)

# Navigate
cd /var/log             # go to absolute path
cd ..                   # go up one level
cd ~                    # go to home directory
cd -                    # go back to previous directory

# Create and remove
mkdir -p projects/week2/server    # create nested dirs (-p = no error if exists)
rm file.txt             # remove file
rm -rf directory/       # remove directory recursively (DANGEROUS — no undo!)
rmdir empty_dir/        # remove empty directory only

# Copy and move
cp source.txt dest.txt              # copy file
cp -r source_dir/ dest_dir/        # copy directory
mv old_name.txt new_name.txt       # rename/move
```

### 4.3 File Operations & Viewing

```bash
# View files
cat file.txt            # print entire file
less file.txt           # scrollable view (q to quit, /search to find)
head -n 20 file.txt     # first 20 lines
tail -n 20 file.txt     # last 20 lines
tail -f /var/log/syslog # FOLLOW the file in real-time (for log watching!)

# Create and edit
touch newfile.txt       # create empty file (or update timestamp)
nano file.txt           # simple editor (Ctrl+O save, Ctrl+X exit)
vim file.txt            # powerful editor (i to insert, :wq to save+quit)

# Search within files
grep "error" logs.txt                   # find lines containing "error"
grep -i "error" logs.txt               # case-insensitive
grep -n "error" logs.txt               # show line numbers
grep -r "TODO" ./src/                  # search recursively in directory
grep -v "DEBUG" logs.txt               # lines NOT containing "DEBUG"

# Combine with pipe (|) — output of left becomes input of right
cat server.log | grep "ERROR" | tail -50   # last 50 error lines
```

### 4.4 File Permissions

```bash
# See permissions
ls -la
# Output: -rw-r--r-- 1 alice users 4096 Jul 7 10:00 file.txt
#          ↑↑↑↑↑↑↑↑↑
#          | ||| |||
#          | ||| ||└── other: r (read only)
#          | ||| |└─── other: no write
#          | ||| └──── other: no execute
#          | ||└────── group: r (read only)
#          | |└─────── group: no write
#          | └──────── group: no execute
#          | ─────────────────────────────
#          └────────── owner: rw (read + write)
```

```bash
# Change permissions with chmod
chmod 755 script.sh    # rwxr-xr-x (owner: all, group+other: read+execute)
chmod 644 config.txt   # rw-r--r-- (owner: read+write, others: read only)
chmod +x script.sh     # add execute permission for everyone
chmod -w file.txt      # remove write permission

# Permission numbers — memorize these:
# 7 = rwx (4+2+1)
# 6 = rw- (4+2)
# 5 = r-x (4+1)
# 4 = r-- (4)
# 0 = --- (nothing)

# Change owner
chown alice:users file.txt          # change owner and group
sudo chown -R www-data:www-data /var/www/  # change recursively

# Run as superuser
sudo command_here       # run with root privileges
sudo !!                 # re-run last command with sudo
```

### 4.5 Process Management

```bash
# View running processes
ps aux                  # all processes, with user and CPU/memory
ps aux | grep python    # find Python processes
top                     # live process monitor (q to quit)
htop                    # better interactive monitor (apt install htop)

# Kill a process
kill 1234               # send SIGTERM (graceful shutdown) to PID 1234
kill -9 1234            # send SIGKILL (force kill) — last resort
pkill python            # kill by process name

# Find what's using a port
ss -tulpn | grep :8080      # show what's listening on port 8080
lsof -i :8080               # same thing (apt install lsof)
fuser 8080/tcp              # another way

# Run in background
python3 server.py &         # & runs in background
nohup python3 server.py &   # nohup = keep running after logout
jobs                        # list background jobs
fg 1                        # bring job 1 to foreground
bg 1                        # send job 1 to background
```

### 4.6 SSH — Working on Remote Servers

```bash
# Connect to a remote server
ssh user@server_ip                  # basic connect
ssh -p 2222 user@server_ip          # custom port
ssh -i ~/.ssh/mykey.pem user@server_ip  # with private key

# Generate an SSH key pair (do this once!)
ssh-keygen -t ed25519 -C "your@email.com"
# Creates:
# ~/.ssh/id_ed25519       ← private key (NEVER share this)
# ~/.ssh/id_ed25519.pub   ← public key (put this on servers)

# Copy your public key to a server
ssh-copy-id user@server_ip
# Or manually: cat ~/.ssh/id_ed25519.pub → add to server's ~/.ssh/authorized_keys

# SCP — copy files to/from server
scp file.txt user@server:/home/user/     # local → remote
scp user@server:/home/user/file.txt ./   # remote → local
scp -r ./project user@server:/home/user/ # directory

# Tunnel: access remote port locally
ssh -L 5432:localhost:5432 user@server   # access remote PostgreSQL locally
```

### 4.7 Networking Commands

```bash
# Test connectivity
ping google.com             # basic connectivity
ping -c 4 google.com        # ping exactly 4 times
traceroute google.com       # trace route (path) to destination

# HTTP requests from terminal
curl https://api.github.com/users/torvalds     # GET request
curl -I https://google.com                      # headers only
curl -X POST -d '{"key":"val"}' -H "Content-Type: application/json" URL

# Download files
wget https://example.com/file.zip
curl -O https://example.com/file.zip

# Check open ports and connections
netstat -tulpn              # all listening ports
ss -tulpn                   # modern alternative to netstat
```

### 4.8 Useful Tools & Shortcuts

```bash
# Search for files
find /var/log -name "*.log"           # find by name
find . -name "*.py" -mtime -7         # modified in last 7 days
find . -size +10M                     # files larger than 10MB
which python3                         # find where a command lives

# Disk usage
df -h                      # disk space of all filesystems
du -sh ./project/          # size of a directory
du -sh * | sort -rh        # size of each item, sorted

# Text processing
wc -l file.txt             # count lines
sort file.txt              # sort alphabetically
sort -n numbers.txt        # sort numerically
uniq sorted.txt            # remove consecutive duplicates
cut -d',' -f1 data.csv     # get first column of CSV

# Cron jobs — scheduled tasks
crontab -e                 # edit your cron jobs
crontab -l                 # list your cron jobs

# Format: minute hour day month weekday command
# Examples:
# */5 * * * * /path/to/script.sh       # every 5 minutes
# 0 2 * * * /path/to/backup.sh         # every day at 2am
# 0 9 * * 1 /path/to/weekly.sh         # every Monday at 9am

# Terminal shortcuts (memorize these!)
Ctrl+C    # kill current process
Ctrl+Z    # suspend process (bg to resume in background)
Ctrl+L    # clear terminal
Ctrl+R    # reverse search command history
!!        # repeat last command
!$        # last argument of previous command
Ctrl+A    # move cursor to beginning of line
Ctrl+E    # move cursor to end of line
```

### 4.9 Shell Scripting Basics

```bash
#!/bin/bash
# deploy.sh — a simple deployment script

set -e          # exit on any error
set -u          # exit if undefined variable used
set -o pipefail # exit if any command in a pipe fails

# Variables
APP_DIR="/var/www/myapp"
LOG_FILE="/var/log/deploy.log"
TIMESTAMP=$(date +"%Y-%m-%d %H:%M:%S")

# Functions
log() {
    echo "[$TIMESTAMP] $1" | tee -a "$LOG_FILE"
}

# Conditionals
if [ ! -d "$APP_DIR" ]; then
    log "ERROR: App directory not found: $APP_DIR"
    exit 1
fi

# Execute
log "Starting deployment..."
cd "$APP_DIR"
git pull origin main
pip install -r requirements.txt
systemctl restart myapp
log "Deployment complete!"
```

```bash
# Make it executable and run
chmod +x deploy.sh
./deploy.sh
```

> 🔥 **Exercise:** Write a bash script that:
> 1. Creates a log directory if it doesn't exist
> 2. Runs your Python server in the background
> 3. Saves the PID to a file so you can kill it later
> 4. Writes startup info (timestamp, PID) to a log file

---

## 5. Databases — SQL Fundamentals (PostgreSQL)

> **Goal:** PostgreSQL. CREATE, SELECT, JOIN, INDEX. Understand what a query plan is. Run EXPLAIN on your queries from day one.

### 5.1 Setup PostgreSQL

```bash
# Install PostgreSQL
sudo apt update
sudo apt install postgresql postgresql-contrib -y

# Start the service
sudo systemctl start postgresql
sudo systemctl enable postgresql    # start on boot

# Connect as the postgres superuser
sudo -u postgres psql

# Inside psql:
\l          # list all databases
\c mydb     # connect to mydb
\dt         # list tables in current database
\d users    # describe 'users' table
\q          # quit

# Create a database and user for your app
sudo -u postgres psql -c "CREATE USER appuser WITH PASSWORD 'secretpass';"
sudo -u postgres psql -c "CREATE DATABASE urlshortener OWNER appuser;"

# Connect with your app user
psql -U appuser -d urlshortener -h localhost
```

### 5.2 Data Types — Choose Wisely

```sql
-- Common PostgreSQL data types
-- Integer types
id        SERIAL PRIMARY KEY    -- auto-increment int (alias for INT + SEQUENCE)
id        BIGSERIAL PRIMARY KEY -- use for large tables
count     INTEGER               -- 4-byte int (-2B to 2B)
flags     SMALLINT              -- 2-byte int (-32K to 32K)

-- Text types
name      VARCHAR(255)          -- variable length, max 255 chars
body      TEXT                  -- unlimited length text (use for large text)
code      CHAR(8)               -- fixed length, padded with spaces

-- Numeric
price     NUMERIC(10, 2)        -- exact decimal: 10 digits, 2 after point
rate      REAL                  -- floating point (inexact — don't use for money!)
amount    MONEY                 -- money type (locale-specific)

-- Boolean
is_active BOOLEAN DEFAULT true

-- Date/Time — use timestamptz ALWAYS (stores timezone)
created_at TIMESTAMPTZ DEFAULT NOW()
updated_at TIMESTAMPTZ DEFAULT NOW()
birth_date DATE

-- UUID — great for distributed systems
id UUID DEFAULT gen_random_uuid() PRIMARY KEY

-- JSON — when you need flexible data
metadata  JSONB    -- binary JSON, indexable (prefer over JSON)
config    JSON     -- text JSON, not indexable
```

### 5.3 CREATE TABLE — Design Your Schema

```sql
-- Create the URL shortener schema
CREATE TABLE urls (
    id          BIGSERIAL PRIMARY KEY,
    short_code  VARCHAR(10)  NOT NULL UNIQUE,
    long_url    TEXT         NOT NULL,
    created_by  VARCHAR(100),
    is_active   BOOLEAN      DEFAULT true,
    expires_at  TIMESTAMPTZ,
    created_at  TIMESTAMPTZ  DEFAULT NOW(),
    updated_at  TIMESTAMPTZ  DEFAULT NOW()
);

CREATE TABLE clicks (
    id          BIGSERIAL PRIMARY KEY,
    url_id      BIGINT       NOT NULL REFERENCES urls(id) ON DELETE CASCADE,
    clicked_at  TIMESTAMPTZ  DEFAULT NOW(),
    ip_address  INET,                      -- PostgreSQL IP address type
    user_agent  TEXT,
    referer     TEXT,
    country     VARCHAR(2)                 -- ISO country code
);

-- Add an updated_at trigger (auto-update on changes)
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER urls_updated_at
    BEFORE UPDATE ON urls
    FOR EACH ROW EXECUTE FUNCTION update_updated_at();
```

### 5.4 CRUD Operations

```sql
-- ── CREATE ────────────────────────────────────────────────────────

-- Insert one row
INSERT INTO urls (short_code, long_url, created_by)
VALUES ('abc12345', 'https://github.com/torvalds/linux', 'alice@example.com');

-- Insert and return the created row
INSERT INTO urls (short_code, long_url)
VALUES ('xyz99999', 'https://python.org')
RETURNING id, short_code, created_at;

-- Insert multiple rows
INSERT INTO urls (short_code, long_url) VALUES
    ('aaa11111', 'https://google.com'),
    ('bbb22222', 'https://github.com'),
    ('ccc33333', 'https://postgresql.org');

-- ── READ ──────────────────────────────────────────────────────────

-- Select all columns
SELECT * FROM urls;

-- Select specific columns
SELECT id, short_code, long_url, created_at FROM urls;

-- Filter with WHERE
SELECT * FROM urls WHERE is_active = true;
SELECT * FROM urls WHERE short_code = 'abc12345';
SELECT * FROM urls WHERE created_at > '2024-01-01';
SELECT * FROM urls WHERE long_url LIKE '%github%';    -- pattern match
SELECT * FROM urls WHERE long_url ILIKE '%GITHUB%';   -- case-insensitive

-- Sorting
SELECT * FROM urls ORDER BY created_at DESC;
SELECT * FROM urls ORDER BY short_code ASC, created_at DESC;

-- Limit and offset (pagination)
SELECT * FROM urls ORDER BY created_at DESC LIMIT 10 OFFSET 0;   -- page 1
SELECT * FROM urls ORDER BY created_at DESC LIMIT 10 OFFSET 10;  -- page 2

-- ── UPDATE ────────────────────────────────────────────────────────

UPDATE urls SET is_active = false WHERE short_code = 'abc12345';
UPDATE urls SET long_url = 'https://new-url.com', updated_at = NOW()
WHERE id = 1;

-- Update and return
UPDATE urls SET is_active = false
WHERE id = 1
RETURNING id, short_code, is_active;

-- ── DELETE ────────────────────────────────────────────────────────

DELETE FROM urls WHERE id = 1;
DELETE FROM urls WHERE expires_at < NOW();       -- delete expired URLs
DELETE FROM urls WHERE short_code = 'abc12345' RETURNING *;
```

### 5.5 JOINs — Connecting Tables

```sql
-- Get click count for each URL (INNER JOIN)
SELECT
    u.short_code,
    u.long_url,
    COUNT(c.id) AS click_count
FROM urls u
INNER JOIN clicks c ON u.id = c.url_id
GROUP BY u.id, u.short_code, u.long_url
ORDER BY click_count DESC;

-- Include URLs with ZERO clicks (LEFT JOIN)
SELECT
    u.short_code,
    u.long_url,
    COUNT(c.id) AS click_count,
    MAX(c.clicked_at) AS last_clicked
FROM urls u
LEFT JOIN clicks c ON u.id = c.url_id
GROUP BY u.id, u.short_code, u.long_url
ORDER BY click_count DESC;

-- Clicks with URL info
SELECT
    c.clicked_at,
    c.ip_address,
    c.country,
    u.short_code,
    u.long_url
FROM clicks c
INNER JOIN urls u ON c.url_id = u.id
WHERE u.short_code = 'abc12345'
ORDER BY c.clicked_at DESC
LIMIT 100;
```

**JOIN types visualized:**

```
INNER JOIN — only rows with matching records in BOTH tables
LEFT JOIN  — all from left table + matching from right (NULL if no match)
RIGHT JOIN — all from right table + matching from left (NULL if no match)
FULL JOIN  — all rows from both tables (NULL where no match)

LEFT JOIN is what you want 90% of the time.
```

### 5.6 Aggregations & Grouping

```sql
-- Basic aggregates
SELECT
    COUNT(*) AS total_urls,
    COUNT(CASE WHEN is_active THEN 1 END) AS active_urls,
    MAX(created_at) AS newest_url,
    MIN(created_at) AS oldest_url
FROM urls;

-- GROUP BY — aggregate per group
SELECT
    DATE_TRUNC('day', clicked_at) AS day,
    COUNT(*) AS clicks_per_day
FROM clicks
WHERE clicked_at >= NOW() - INTERVAL '30 days'
GROUP BY DATE_TRUNC('day', clicked_at)
ORDER BY day;

-- HAVING — filter groups (like WHERE but after GROUP BY)
SELECT
    url_id,
    COUNT(*) AS click_count
FROM clicks
GROUP BY url_id
HAVING COUNT(*) > 100      -- only URLs with more than 100 clicks
ORDER BY click_count DESC;
```

### 5.7 Indexes — Make Queries Fast

```sql
-- Without an index, PostgreSQL scans EVERY row to find matches.
-- That's O(n). With an index, it's O(log n).

-- Create indexes on columns you filter or sort by
CREATE INDEX idx_urls_short_code ON urls(short_code);
CREATE INDEX idx_clicks_url_id ON clicks(url_id);
CREATE INDEX idx_clicks_clicked_at ON clicks(clicked_at);
CREATE INDEX idx_urls_created_at ON urls(created_at DESC);

-- Composite index — when you filter by multiple columns together
CREATE INDEX idx_clicks_url_date ON clicks(url_id, clicked_at DESC);

-- Partial index — only index rows matching a condition (smaller, faster!)
CREATE INDEX idx_urls_active ON urls(short_code) WHERE is_active = true;

-- Unique index (also enforces uniqueness constraint)
CREATE UNIQUE INDEX idx_urls_short_code_unique ON urls(short_code);

-- View existing indexes
SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 'urls';

-- Remove an index
DROP INDEX idx_urls_short_code;
```

### 5.8 EXPLAIN — Understand Your Query

```sql
-- ALWAYS run EXPLAIN on queries — especially slow ones!

-- See the query plan (estimated costs)
EXPLAIN SELECT * FROM urls WHERE short_code = 'abc12345';

-- See ACTUAL execution stats (runs the query!)
EXPLAIN ANALYZE SELECT * FROM urls WHERE short_code = 'abc12345';

-- Full output with buffers
EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT) 
SELECT * FROM urls WHERE short_code = 'abc12345';
```

**Reading EXPLAIN output:**

```
Seq Scan on urls  (cost=0.00..355.00 rows=1 width=200)
  Filter: (short_code = 'abc12345')

↑ BAD: "Seq Scan" = scanning every row. Add an index!

After adding index:

Index Scan using idx_urls_short_code on urls  (cost=0.28..8.30 rows=1 width=200)
  Index Cond: (short_code = 'abc12345')

↑ GOOD: "Index Scan" = using the index, much faster!
```

### 5.9 Connect PostgreSQL to Python

```python
# Install psycopg2 — PostgreSQL adapter for Python
# pip install psycopg2-binary

import psycopg2
from psycopg2.extras import RealDictCursor

# ─── Connection ───────────────────────────────────────────────────

def get_connection():
    """Get a database connection."""
    return psycopg2.connect(
        host="localhost",
        port=5432,
        database="urlshortener",
        user="appuser",
        password="secretpass"
    )


# ─── URL Operations ───────────────────────────────────────────────

def create_url(short_code: str, long_url: str, created_by: str = None) -> dict:
    """Insert a new URL and return it."""
    sql = """
        INSERT INTO urls (short_code, long_url, created_by)
        VALUES (%s, %s, %s)
        RETURNING id, short_code, long_url, created_at
    """
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (short_code, long_url, created_by))
            result = cur.fetchone()
            conn.commit()
            return dict(result)


def get_url_by_code(short_code: str) -> dict | None:
    """Get a URL by its short code."""
    sql = """
        SELECT id, short_code, long_url, is_active, expires_at, created_at
        FROM urls
        WHERE short_code = %s AND is_active = true
    """
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (short_code,))
            result = cur.fetchone()
            return dict(result) if result else None


def record_click(url_id: int, ip_address: str = None, user_agent: str = None):
    """Record a click event."""
    sql = """
        INSERT INTO clicks (url_id, ip_address, user_agent)
        VALUES (%s, %s, %s)
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (url_id, ip_address, user_agent))
            conn.commit()


def get_url_stats(short_code: str) -> dict | None:
    """Get URL with click statistics."""
    sql = """
        SELECT
            u.id,
            u.short_code,
            u.long_url,
            u.created_at,
            COUNT(c.id) AS total_clicks,
            MAX(c.clicked_at) AS last_clicked
        FROM urls u
        LEFT JOIN clicks c ON u.id = c.url_id
        WHERE u.short_code = %s
        GROUP BY u.id, u.short_code, u.long_url, u.created_at
    """
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, (short_code,))
            result = cur.fetchone()
            return dict(result) if result else None


# ─── Usage Example ────────────────────────────────────────────────

if __name__ == "__main__":
    # Create a short URL
    url = create_url("abc12345", "https://github.com/torvalds/linux", "alice@example.com")
    print(f"Created: {url}")

    # Record a click
    record_click(url["id"], ip_address="127.0.0.1", user_agent="curl/7.68.0")

    # Get stats
    stats = get_url_stats("abc12345")
    print(f"Stats: {stats}")
```

> ⚠️ **NEVER** use f-strings to build SQL queries — that's SQL injection!
> ```python
> # ❌ DANGEROUS — SQL injection vulnerability!
> cur.execute(f"SELECT * FROM urls WHERE code = '{user_input}'")
>
> # ✅ SAFE — use parameterized queries!
> cur.execute("SELECT * FROM urls WHERE code = %s", (user_input,))
> ```

### 5.10 Transactions — ACID Properties

```sql
-- A transaction groups operations — all succeed or all fail
-- This is the 'A' (Atomicity) in ACID

BEGIN;
    -- Debit from account A
    UPDATE accounts SET balance = balance - 100 WHERE id = 1;
    -- Credit to account B
    UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;  -- If any error occurs, use ROLLBACK instead

-- ACID properties:
-- Atomicity    — all operations succeed or none do
-- Consistency  — database stays in valid state
-- Isolation    — concurrent transactions don't interfere
-- Durability   — committed data survives crashes
```

```python
# Transactions in Python
def transfer_amount(from_id: int, to_id: int, amount: float):
    """Transfer money between accounts — atomic operation."""
    with get_connection() as conn:
        try:
            with conn.cursor() as cur:
                # Debit
                cur.execute(
                    "UPDATE accounts SET balance = balance - %s WHERE id = %s",
                    (amount, from_id)
                )
                # Credit
                cur.execute(
                    "UPDATE accounts SET balance = balance + %s WHERE id = %s",
                    (amount, to_id)
                )
            conn.commit()   # both succeed → commit
        except Exception as e:
            conn.rollback() # any failure → rollback both
            raise e
```

---

## 6. Git — Beyond the Basics

> **Goal:** Branching strategies, rebasing, merge conflicts, git bisect. Commit messages that don't say "fix stuff".

### 6.1 Branching — Work in Isolation

```bash
# Create and switch to a new branch
git checkout -b feature/url-expiry
# or (modern syntax)
git switch -c feature/url-expiry

# List all branches
git branch              # local branches
git branch -r           # remote branches
git branch -a           # all branches

# Switch to a branch
git checkout main
git switch main         # modern syntax

# Push branch to remote
git push origin feature/url-expiry

# Delete a branch
git branch -d feature/url-expiry       # safe delete (only if merged)
git branch -D feature/url-expiry       # force delete (even if not merged)
git push origin --delete feature/url-expiry  # delete remote branch
```

### 6.2 Commit Messages — The Right Way

```bash
# BAD commit messages (you will see these in the wild):
git commit -m "fix"
git commit -m "stuff"
git commit -m "wip"
git commit -m "changes"
git commit -m "update"

# GOOD commit messages follow this format:
# <type>(<scope>): <short summary>
#
# [optional body]
# [optional footer]

git commit -m "feat(urls): add expiry date support to URL model

Add expires_at TIMESTAMPTZ column to the urls table.
Update redirect handler to check expiry before returning URL.
Add migration script for existing rows.

Closes #42"

# Types:
# feat:     new feature
# fix:      bug fix
# docs:     documentation change
# refactor: code change that neither fixes a bug nor adds a feature
# test:     adding or updating tests
# chore:    build process, dependency updates
# perf:     performance improvement
```

### 6.3 Rebasing — Keep History Clean

```bash
# Scenario: you branched from main, main has moved forward
#
# Before rebase:
# main:    A - B - C
#                   \
# feature:           D - E
#
# After rebase (feature replays on top of current main):
# main:    A - B - C - F - G
#                             \
# feature:                     D' - E'

# Rebase your feature branch onto main
git checkout feature/url-expiry
git fetch origin
git rebase origin/main

# If there are conflicts, resolve them, then:
git add .
git rebase --continue
# or abort if you want to undo:
git rebase --abort

# Interactive rebase — clean up commits before merging
git rebase -i HEAD~4   # squash/reword/reorder last 4 commits

# In the interactive editor:
# pick   abc1234 feat: add url model         ← keep as is
# squash def5678 fix typo                    ← combine into previous commit
# reword ghi9012 wip                         ← rename this commit
# drop   jkl3456 debug: console.log          ← delete this commit entirely
```

### 6.4 Merge Conflicts — Don't Panic

```bash
# When a merge/rebase conflict happens, git marks the file:
<<<<<<< HEAD (your current branch)
long_url = request.get("url")
=======
long_url = request.json.get("url", "")
>>>>>>> feature/better-parsing (incoming branch)

# To resolve:
# 1. Open the file
# 2. Choose which version is correct (or combine them)
# 3. Remove the conflict markers (<<<, ===, >>>)
# 4. Save the file
# 5. git add the resolved file
# 6. git commit (for merge) or git rebase --continue (for rebase)

# Use a visual merge tool (optional)
git mergetool       # opens configured merge tool
```

### 6.5 git bisect — Find the Bug Commit

```bash
# Scenario: your tests pass on commit A but fail on commit B.
# git bisect finds EXACTLY which commit introduced the bug.

git bisect start
git bisect bad              # current commit is bad
git bisect good a1b2c3d4    # this commit was good

# Git checks out the middle commit.
# Test if the bug is present, then:
git bisect good             # this commit is good, bug is later
git bisect bad              # this commit is bad, bug is earlier

# Git keeps halving the range until it finds the exact commit.
# Output: "abc1234 is the first bad commit"

# Automate it!
git bisect run python3 -m pytest tests/test_urls.py
# Git will automatically mark good/bad based on exit code (0 = good)

# Always end with:
git bisect reset            # return to original HEAD
```

### 6.6 Useful Git Commands You'll Use Daily

```bash
# View history
git log --oneline -20                           # last 20 commits, compact
git log --oneline --graph --all                 # visual branch graph
git log --author="Alice" --since="1 week ago"   # filter by author/date

# See what changed
git diff                    # unstaged changes
git diff --staged           # staged changes (what's in next commit)
git diff main..feature      # difference between branches
git show abc1234            # see a specific commit's changes

# Undo things
git restore file.txt        # discard unstaged changes in a file
git restore --staged file.txt   # unstage a file (don't discard changes)
git reset HEAD~1            # undo last commit (keep changes staged)
git reset --hard HEAD~1     # undo last commit + discard all changes ⚠️

# Stash — temporarily save work in progress
git stash                   # stash current changes
git stash pop               # restore the stash
git stash list              # see all stashes
git stash drop stash@{0}    # delete a stash

# Tags
git tag v1.0.0              # create a tag
git tag -a v1.0.0 -m "Release version 1.0.0"   # annotated tag
git push origin v1.0.0      # push a tag
git tag -l                  # list all tags
```

---

## 7. Mini Projects

### 🚀 Project 1: URL Shortener (Phase 1 Project)

Build a URL shortener with:
- PostgreSQL backend (no ORM, raw SQL)
- Raw Python HTTP server (no framework)
- Redirect tracking and click analytics
- Deployed on a VPS manually

**Requirements:**
- `POST /shorten` → create short URL, store in PostgreSQL
- `GET /r/<code>` → redirect to long URL, record click
- `GET /stats/<code>` → view click count and history
- `GET /urls` → list all URLs with click counts

**Starter Schema:**
```sql
-- Run this to bootstrap your database
CREATE TABLE urls (
    id          BIGSERIAL PRIMARY KEY,
    short_code  VARCHAR(10) NOT NULL UNIQUE,
    long_url    TEXT NOT NULL,
    created_at  TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE clicks (
    id         BIGSERIAL PRIMARY KEY,
    url_id     BIGINT REFERENCES urls(id) ON DELETE CASCADE,
    clicked_at TIMESTAMPTZ DEFAULT NOW(),
    ip_address INET
);

CREATE INDEX idx_urls_short_code ON urls(short_code);
CREATE INDEX idx_clicks_url_id ON clicks(url_id);
```

**Files to create:**
```
url_shortener/
├── db.py           ← database connection + SQL queries
├── parser.py       ← HTTP request parser
├── response.py     ← HTTP response builder
├── handlers.py     ← route handlers
├── server.py       ← main server + routing
├── schema.sql      ← database schema
└── README.md       ← how to run it
```

---

### 📝 Project 2: Server Log Analyzer

Write a Python script that:

1. Reads a web server access log file
2. Parses each line into structured data
3. Stores results in PostgreSQL
4. Outputs a report: top 10 URLs, top IPs, error rate

```python
# log_format: 127.0.0.1 - - [07/Jul/2024:10:00:00 +0000] "GET /api/users HTTP/1.1" 200 512
import re
from datetime import datetime

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<path>\S+) (?P<protocol>\S+)" '
    r'(?P<status>\d+) (?P<size>\d+)'
)

def parse_log_line(line: str) -> dict | None:
    """Parse a single access log line."""
    match = LOG_PATTERN.match(line)
    if not match:
        return None
    
    data = match.groupdict()
    return {
        "ip": data["ip"],
        "time": datetime.strptime(data["time"], "%d/%b/%Y:%H:%M:%S %z"),
        "method": data["method"],
        "path": data["path"],
        "status": int(data["status"]),
        "size": int(data["size"]),
    }

# Your task: complete this script to:
# 1. Read a log file line by line
# 2. Parse each line using parse_log_line()
# 3. Count: total requests, errors (5xx), unique IPs
# 4. Find: top 10 most-visited paths
# 5. Calculate: error rate (errors / total * 100)
```

---

### 🔧 Project 3: Git Workflow Practice

Practice the full development workflow:

```bash
# 1. Initialize a new Git repo
git init url-shortener
cd url-shortener
git checkout -b main

# 2. Create initial commit
echo "# URL Shortener" > README.md
git add README.md
git commit -m "chore: initialize repository"

# 3. Create a feature branch
git checkout -b feat/url-model

# 4. Work on the feature (create db.py, schema.sql)
# ... write code ...
git add db.py schema.sql
git commit -m "feat(db): add URL and click models with PostgreSQL"

# 5. Add another commit
git commit -m "feat(db): add index on short_code for fast lookups"

# 6. Squash commits before merging (interactive rebase)
git rebase -i HEAD~2
# → squash second commit into first

# 7. Merge back to main
git checkout main
git merge --no-ff feat/url-model -m "feat: add URL model with PostgreSQL"

# 8. Tag the release
git tag -a v0.1.0 -m "Initial URL model"
```

---

## 8. Week 2 Checklist

### Internet Fundamentals
- [ ] Can explain the TCP/IP model in plain English
- [ ] Know what DNS does and have run `dig` to trace DNS resolution
- [ ] Understand HTTP request/response structure (headers, body, status codes)
- [ ] Know the difference between GET, POST, PUT, PATCH, DELETE
- [ ] Have read real HTTP headers using `curl -v`
- [ ] Understand what TLS does and why it matters
- [ ] Have tested an API with Postman or `curl`

### Raw HTTP Server
- [ ] Built a working TCP socket server from scratch
- [ ] Can parse an HTTP request string into method, path, headers, body
- [ ] Built an HTTP response builder with proper headers
- [ ] Implemented routing (match path → handler function)
- [ ] Server handles multiple concurrent connections (threading)
- [ ] Know exactly what FastAPI/Express hides from you

### Linux & CLI
- [ ] Navigate the filesystem without thinking (`cd`, `ls`, `pwd`, `find`)
- [ ] Manage files confidently (`cp`, `mv`, `rm`, `mkdir`)
- [ ] Understand and set file permissions (`chmod`, `chown`)
- [ ] Kill a process by name or port
- [ ] Connect to a remote server via SSH with a key pair
- [ ] Watch logs in real-time (`tail -f`)
- [ ] Write a simple bash script with variables, conditionals, and functions

### SQL & PostgreSQL
- [ ] Can install and connect to PostgreSQL
- [ ] Designed a schema for the URL shortener (urls + clicks tables)
- [ ] Can write all CRUD operations (INSERT, SELECT, UPDATE, DELETE)
- [ ] Understand LEFT JOIN vs INNER JOIN with examples
- [ ] Know when to add an index and created indexes on your schema
- [ ] Have run `EXPLAIN ANALYZE` on at least one query
- [ ] Never built a SQL query with f-strings (only parameterized queries!)
- [ ] Connected Python to PostgreSQL with psycopg2

### Git
- [ ] Create feature branches for every change
- [ ] Write commit messages following the conventional commits format
- [ ] Have performed an interactive rebase to clean up commits
- [ ] Resolved at least one merge conflict
- [ ] Used `git stash` to save work in progress
- [ ] Tagged a release with `git tag`

### Phase 1 Project
- [ ] URL shortener works end-to-end (create → redirect → stats)
- [ ] Data stored in PostgreSQL (not in-memory)
- [ ] Server built with raw Python sockets (no framework)
- [ ] Click analytics work and are queryable

---

> 🏁 **You've completed Phase 1 of the Top 1% Backend Roadmap.**
> 
> **Next up → Phase 2 (Week 7+):** REST API design, FastAPI/Express, advanced database design, Redis caching, authentication, async workers, testing, and Docker.
> 
> **The rule stays the same:** Build before you learn. Every section ends with a real project.
