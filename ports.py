import socket

host = "127.0.0.1"  # your own computer
ports = {
    22: "SSH",
    80: "HTTP",
    135: "RPC",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP",
}

for port, name in ports.items():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        result = s.connect_ex((host, port))
        if result == 0:
            print(f"Port {port} ({name}): OPEN")
        else:
            print(f"Port {port} ({name}): CLOSED")
