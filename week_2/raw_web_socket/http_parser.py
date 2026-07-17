def parse_request(raw_request: str) -> dict:
    lines = raw_request.split("\r\n")

    # first line : get path
    request_line = lines[0]
    parts = request_line.split(" ")

    if len(parts) < 3:
        return {"error": "Invalid HTTP request line"}
        
    method, path, version = parts
    
    # parse query string from path
    query_params = {}
    if "?" in path:
        path, query_string = path.split("?", 1)
        for param in query_string.split("&"):
            if "=" in param:
                key, value = param.split("=", 1)
                query_params[key] = value
    

    headers = {}
    body_start = 0
    for i, line in enumerate(lines[1:], 1):
        if line == "":
            body_start = i + 1
            break
        
        #split header into key and value
        if ":" in line:
            key, value = line.split(":", 1)
            headers[key.strip().lower()] = value.strip()

    body = "\r\n".join(lines[body_start:]) if body_start else ""

    return {
        "method":method,
        "path":path,
        "query":query_params,
        "headers":headers,
        "body":body,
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
print(f"Headers: {parsed['headers']}")
print(f"Path: {parsed['path']}")          # /api/users
print(f"Query: {parsed['query']}")        # {'role': 'admin'}
print(f"Body: {parsed['body']}")          # {"name": "Alice", "age": 25}
