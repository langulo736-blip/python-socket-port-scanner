#!/usr/bin/env python3
"""
Simple multithreaded TCP port scanner.

Scans a range of ports on a target host using TCP connect scans and reports
which ports are open.

Only scan hosts you own or have explicit permission to test.

Examples:
    python port_scanner.py                      # scan localhost, ports 1-1024
    python port_scanner.py 127.0.0.1 -s 1 -e 100
    python port_scanner.py scanme.nmap.org -s 20 -e 100 -t 1.5
"""
from __future__ import annotations

import argparse
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor

MIN_PORT = 1
MAX_PORT = 65535


def resolve_host(target: str) -> str:
    """Convert a hostname or IP string into an IPv4 address.

    Raises:
        socket.gaierror: if the name cannot be resolved.
    """
    return socket.gethostbyname(target)


def get_service_name(port: int) -> str:
    """Return the common service name for a port (e.g. 80 -> 'http')."""
    try:
        return socket.getservbyport(port, "tcp")
    except OSError:
        return "unknown"


def scan_port(ip: str, port: int, timeout: float) -> bool:
    """Try to open a TCP connection to one port.

    Returns:
        True if the connection succeeded (port is open), otherwise False.
    """
    # The 'with' block guarantees the socket is closed, even on errors.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            # connect_ex returns 0 on success instead of raising an exception.
            return sock.connect_ex((ip, port)) == 0
        except OSError:
            # Network unreachable, permission problems, etc. -> treat as closed.
            return False


def scan_range(ip: str, start: int, end: int, timeout: float, workers: int) -> list[int]:
    """Scan ports start..end (inclusive) concurrently and return open ports."""
    ports = range(start, end + 1)
    open_ports = []

    # Threads let many slow connection attempts run at the same time.
    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = executor.map(lambda p: scan_port(ip, p, timeout), ports)
        for port, is_open in zip(ports, results):
            if is_open:
                open_ports.append(port)
                print(f"  [OPEN] Port {port:<5} ({get_service_name(port)})")

    return open_ports


def valid_port(value: str) -> int:
    """argparse type: make sure a port is an integer from 1 to 65535."""
    try:
        port = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a number")
    if not MIN_PORT <= port <= MAX_PORT:
        raise argparse.ArgumentTypeError(f"port must be between {MIN_PORT} and {MAX_PORT}")
    return port


def parse_args() -> argparse.Namespace:
    """Define and parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Simple TCP port scanner.")
    parser.add_argument("target", nargs="?", default="127.0.0.1",
                        help="hostname or IP to scan (default: 127.0.0.1)")
    parser.add_argument("-s", "--start", type=valid_port, default=1,
                        help="first port to scan (default: 1)")
    parser.add_argument("-e", "--end", type=valid_port, default=1024,
                        help="last port to scan (default: 1024)")
    parser.add_argument("-t", "--timeout", type=float, default=0.5,
                        help="seconds to wait per port (default: 0.5)")
    parser.add_argument("-w", "--workers", type=int, default=100,
                        help="number of concurrent threads (default: 100)")
    return parser.parse_args()


def main() -> int:
    """Program entry point. Returns a process exit code."""
    args = parse_args()

    if args.start > args.end:
        print("Error: start port must be less than or equal to end port.")
        return 1
    if args.timeout <= 0 or args.workers < 1:
        print("Error: timeout must be positive and workers must be at least 1.")
        return 1

    try:
        ip = resolve_host(args.target)
    except socket.gaierror:
        print(f"Error: could not resolve host '{args.target}'.")
        return 1

    print(f"Scanning {args.target} ({ip}) ports {args.start}-{args.end} ...")
    began = time.time()

    try:
        open_ports = scan_range(ip, args.start, args.end, args.timeout, args.workers)
    except KeyboardInterrupt:
        print("\nScan interrupted by user.")
        return 130

    elapsed = time.time() - began
    print(f"\nScan complete in {elapsed:.2f}s. "
          f"{len(open_ports)} open port(s) found: {open_ports or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
