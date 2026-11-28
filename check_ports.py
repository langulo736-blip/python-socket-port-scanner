#!/usr/bin/env python3
"""
Check whether specific common ports (21, 22, 80, 443) are open on a host.

Only scan hosts you own or have explicit permission to test.

Usage:
    python3 check_ports.py                    # checks 127.0.0.1
    python3 check_ports.py scanme.nmap.org    # checks another host
"""
from __future__ import annotations

import socket
import sys

# Ports to check and the service normally found on each.
PORTS = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
}

TIMEOUT = 2  # seconds to wait for each port


def check_port(ip: str, port: int) -> str:
    """Return 'open', 'closed', or 'filtered' (no response) for one port."""
    # The 'with' block closes the socket automatically.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(TIMEOUT)
        try:
            # connect_ex returns 0 if the connection succeeded.
            result = sock.connect_ex((ip, port))
        except socket.timeout:
            return "filtered"
        except OSError:
            return "closed"

    if result == 0:
        return "open"
    # Error code 11 / 35 / 10035 = timed out waiting (usually a firewall).
    if result in (11, 35, 10035):
        return "filtered"
    return "closed"


def main() -> int:
    """Resolve the target, check each port, and print the results."""
    target = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"

    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"Error: could not resolve host '{target}'.")
        return 1

    print(f"Checking ports on {target} ({ip})\n")
    print(f"{'PORT':<8}{'SERVICE':<10}STATUS")
    print("-" * 28)

    try:
        for port, service in PORTS.items():
            status = check_port(ip, port)
            print(f"{port:<8}{service:<10}{status}")
    except KeyboardInterrupt:
        print("\nStopped by user.")
        return 130

    return 0


if __name__ == "__main__":
    sys.exit(main())
