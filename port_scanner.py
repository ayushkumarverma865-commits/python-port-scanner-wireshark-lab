"""Ayush sir ka pehla Python network scanning project.

Sirf apne computer ya apne home lab ke devices par chalana hai.
Kisi aur ke system/network par bina permission scan karna allowed nahi hai.
"""

import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Alt",
}


def is_own_lab_target(host: str) -> bool:
    """Localhost aur private IP ko hi allow karo (home lab safety)."""
    if host.lower() in {"localhost", "127.0.0.1", "::1"}:
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    return ip.is_private or ip.is_loopback


def check_port(host: str, port: int, timeout: float = 0.6) -> bool:
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def scan(host: str) -> list[int]:
    open_ports = []
    with ThreadPoolExecutor(max_workers=20) as pool:
        futures = {pool.submit(check_port, host, port): port for port in COMMON_PORTS}
        for future in as_completed(futures):
            if future.result():
                open_ports.append(futures[future])
    return sorted(open_ports)


def main() -> None:
    print("Python Port Scanner — sirf apne computer/home lab ke liye")
    host = input("Target IP ya localhost likho (example: 127.0.0.1): ").strip()

    if not is_own_lab_target(host):
        print("Ruko: ye project sirf localhost ya private home-lab IP ke liye hai.")
        print("Kisi aur ke system par bina permission scan mat karo.")
        return

    print(f"\n{host} par common ports check ho rahe hain...\n")
    open_ports = scan(host)

    if not open_ports:
        print("Koi common port open nahi mila. Ye bhi ek achha result hai.")
    else:
        print("Open ports:")
        for port in open_ports:
            print(f"  {port:>5}  {COMMON_PORTS[port]}")

    print("\nSeekha kya: open port matlab us service tak network se pahuncha ja sakta hai.")
    print("Jo service zaroori nahi, uska port band rakhna hi security hai.")


if __name__ == "__main__":
    main()
