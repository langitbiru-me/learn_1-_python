import json


def build_response(
    status_code: int,
    body: str,
    content_type: str = "application/json",
    extra_headers: dict = None
) -> bytes :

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

    status_text = STATUS_MESSAGES.get(status_code, "Unknown status")
    body_bytes = body.encode("utf-8")

    headers = {
        "Content-Type": content_type,
        "Content-Length": str(len(body_bytes)),
        "Connection": "close",
        "Server": "MyPythonServer",
    }

    if extra_headers:
        headers.update(extra_headers)

    # Build response
    response_line = f"HTTP/1.1 {status_code} {status_text}\r\n"
    header_lines = "".join(f"{k}: {v}\r\n" for k, v in headers.items())
    
    response = (response_line + header_lines + "\r\n").encode("utf-8") + body_bytes
    return response

    
def html_response(html: str, status_code: int = 200)-> bytes:
    return build_response(status_code, html, content_type="text/html")

def json_response(data: dict, status_code: int = 200) -> bytes:
    return build_response(status_code, json.dumps(data), content_type="application/json")

def redirect_response(location:str, permanent: bool = False) -> bytes:
    status = 301 if permanent else 302
    return build_response(status, "", extra_headers={"Location": location})