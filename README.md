# Port Checker
A simple Python TCP port checker. It tests common ports on a host (`127.0.0.1` by default) and shows whether each one is `OPEN` or `CLOSED`, with its service name.

## How to run
```
python ports.py
```

## Example output
```
Port 22 (SSH): CLOSED
Port 80 (HTTP): CLOSED
Port 135 (RPC): OPEN
Port 443 (HTTPS): CLOSED
Port 445 (SMB): OPEN
Port 3389 (RDP): CLOSED
```

## Note
Only check devices you own or have permission to test.
