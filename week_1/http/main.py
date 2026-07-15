import urllib.request
import json

# get request
url = "https://httpbin.org/get"
with urllib.request.urlopen(url) as response:
    body = response.read().decode("utf-8")
    data = json.loads(body)
    print(f"Status Code: {response.status}")
    print(f"Headers: {response.headers}")
    print(f"Your IP Address: {data['origin']}")

# post request
url = "https://httpbin.org/post"
payload = json.dumps({"name": "John", "age": 30}).encode("utf-8")

req = urllib.request.Request(
    url,
    data=payload,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(req) as response:
    result= json.loads(response.read().decode("utf-8"))
    print(f"Status Code: {response.status}")
    print(f"json.dumps: {json.dumps(result, indent=4)}")