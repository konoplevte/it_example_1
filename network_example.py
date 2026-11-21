import socket
import ssl

HOST = "wttr.in"
PORT = 443

addresses = socket.getaddrinfo(HOST, PORT, socket.AF_INET, socket.SOCK_STREAM)

family, socktype, proto, _, sockaddr = addresses[0]

with socket.socket(family, socktype, proto) as sock:
    sock.settimeout(10)
    sock.connect(sockaddr)

    context = ssl.create_default_context()
    with context.wrap_socket(sock, server_hostname=HOST) as tls_sock:
        path = "/Moscow?format=j1&lang=ru"
        request = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            "Accept: application/json\r\n"
            "Accept-Encoding: identity\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        tls_sock.sendall(request.encode("ascii"))

        data = tls_sock.recv(4096)
        print(data.decode("utf-8", errors="replace"))