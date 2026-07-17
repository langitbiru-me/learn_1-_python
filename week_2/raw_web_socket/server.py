from http_parser import parse_request
import hashlib
from http_response import html_response, build_response, redirect_response, json_response
import socket
import threading
from urllib.parse import unquote_plus
import json

# simple in memory db
URLS_DB = {}
CLICKS_DB = {}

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
    if request["method"] != "POST":
        return build_response(405, '{"error": "Method not allowed"}')

    body = request["body"]
    long_url=None

    if request["headers"].get("content-type") == "application/json":
        try:
            data = json.loads(body)
            long_url = data.get("url")
        except json.JSONDecodeError:
            return json_response({"error": "invalid JSON"}, 400)
    else:
        for part in body.split("&"):
            if part.startswith("url="):
                long_url= unquote_plus(part[4:])
                break
    if not long_url:
        return json_response({"error": "URL is required"}, 400)

    # generate short code
    short_code = hashlib.md5(long_url.encode()).hexdigest()[:8]
    URLS_DB[short_code]=long_url
    CLICKS_DB[short_code]=0

    return json_response({
        "short_code":short_code,
        "short_url":f"http://localhost:8080/r/{short_code}",
        "long_url":long_url,
    }, 201)
    
def handle_redirect(request: dict, short_code: str)-> bytes:
    long_url = URLS_DB.get(short_code)
    if not long_url:
        return json_response({"error":"Not Found"}, 404)

    CLICKS_DB[short_code] = CLICKS_DB.get(short_code, 0)+1
    return redirect_response(long_url)

def handle_stats(request: dict, short_code: str)-> bytes:
    if short_code not in URLS_DB:
        return json_response({"error":"not found"}, 404)
    
    return json_response({
        "short_code": short_code,
        "long_url": URLS_DB[short_code],
        "clicks": CLICKS_DB[short_code]
    })

def handle_list(request: dict) -> bytes:
    urls = [
        {
            "short_code": code,
            "long_url": url,
            "clicks": CLICKS_DB.get(code, 0),
        }
        for code, url in URLS_DB.items()
    ]
    return json_response({"urls": urls, "total": len(urls)})
        
# ----- router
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