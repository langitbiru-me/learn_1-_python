from socket import socket
import socket

# creaate a socket (tcp, ipv4)
server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# allow reuse of port immediately after restart
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# bind to an address and port
server.bind(("0.0.0.0", 8080))

# listen for incoming connections (max 5 queued connections)
server.listen(5)
print("Listening on port 8080...")

try:
    while True:
        client_socket, client_address = server.accept()
        print(f"Connection from {client_address} accepted!")
        
        # receive the http request (raw bytes)
        request_data = client_socket.recv(4096).decode("utf-8")
        print(f"Request : \n{request_data}")
        
        # send response
        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html\r\n"
            "\r\n"
            "<html>"
            "<head><title>My Web</title></head>"
            "<body><h1>hello from Python!</h1></body>"
            "</html>"
        )
        client_socket.sendall(response.encode("utf-8"))
        client_socket.close()

except KeyboardInterrupt:
    print("\nShutting down server gracefully...")
finally:
    server.close()
    print("Server closed.")    