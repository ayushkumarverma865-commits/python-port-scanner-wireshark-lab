# Python Port Scanner + Wireshark Lab

A beginner cybersecurity lab by **Ayush Kumar Verma** to understand how network services expose themselves through open ports, and how to analyse your own network traffic with Wireshark.

> **Lab rule:** Only test your own computer and your own home lab. Never scan or capture anyone else's system or network without permission. The scanner enforces this: it only accepts `localhost` and private home-lab IP addresses.

## How the port scanner works

1. You enter a target: your own computer (`127.0.0.1`) or a private home-lab IP.
2. For each common port — 22 (SSH), 53 (DNS), 80 (HTTP), 443 (HTTPS), and more — Python's `socket` library tries to open a TCP connection.
3. If the connection succeeds, the port is **open** and a service is listening there.
4. If it fails, the port is **closed**.
5. A safety check rejects public IP addresses, so the scanner can never target anyone else's system.

## Run it yourself

You need Python 3 installed.

```bash
python port_scanner.py
```

When asked for a target, type `127.0.0.1` to scan your own computer. Note which ports are open and think about which service runs on each one — and whether you actually need it.

## Wireshark exercises

1. Install [Wireshark](https://www.wireshark.org/) and start a capture on your Wi-Fi/Ethernet interface.
2. Open a website in your browser, then stop the capture.
3. Try these display filters:
   - `dns` — see website names being resolved to IP addresses.
   - `tcp.port == 443` — HTTPS traffic. Notice the data is encrypted and unreadable.
   - Look for the TCP three-way handshake: SYN, SYN-ACK, ACK.
4. Click a packet and explore its layers: Ethernet → IP → TCP/UDP → Application.

## What I am learning

- How open ports expose services, and why unused services should be turned off.
- How DNS resolves names to IP addresses.
- How TCP connections start.
- Why HTTPS traffic stays private even when captured.

## Resources

- Wireshark: https://www.wireshark.org/
- Python socket documentation: https://docs.python.org/3/library/socket.html
