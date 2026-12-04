import socket

# Create a TCP socket (AF_INET = IPv4, SOCK_STREAM = TCP)
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(("example.com", 80))

# Send only the Application-layer HTTP request as raw bytes
request = b"GET / HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n"
s.sendall(request)

# Read the full response until the server closes the connection
while True:
    data = s.recv(4096)
    if not data:
        break
    print(data.decode("ISO-8859-1"), end="")

s.close()
