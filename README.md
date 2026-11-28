# Python Socket Programming and Port Scanner

A set of Python scripts demonstrating TCP client-server communication and basic port scanning, using only the Python standard library (no installs needed).

## Requirements

- Python 3.8 or newer
- No external packages

## Files

| File | Description |
|------|-------------|
| `server.py` | Basic TCP server. Receives messages and sends an automatic reply. |
| `client.py` | Basic TCP client. Sends typed messages to the server. |
| `chat_server.py` | Two-way, turn-based chat server. The server operator types replies. |
| `chat_client.py` | Two-way, turn-based chat client. |
| `port_scanner.py` | Multithreaded TCP port scanner for a range of ports. |
| `check_ports.py` | Checks ports 21 (FTP), 22 (SSH), 80 (HTTP) and 443 (HTTPS). |

## Part 1: Client-Server Communication

Open two terminals in the project folder.

**Basic version**

```
# Terminal 1
python3 server.py

# Terminal 2
python3 client.py
```

Type a message in the client terminal. The server prints it and sends a reply. Type `quit` to end.

**Chat version**

```
# Terminal 1
python3 chat_server.py

# Terminal 2
python3 chat_client.py
```

The client sends first, then the server operator types a reply, and so on. Type `quit` on either side to end.

Both pairs use `127.0.0.1` (localhost) and port `65432`. Always start the server before the client.

## Part 2: Port Scanner

```
python3 port_scanner.py                          # localhost, ports 1-1024
python3 port_scanner.py 127.0.0.1 -s 1 -e 100    # custom range
python3 port_scanner.py <host> -s 20 -e 100 -t 1.5 -w 50
```

| Option | Meaning | Default |
|--------|---------|---------|
| `target` | Hostname or IP to scan | `127.0.0.1` |
| `-s`, `--start` | First port | `1` |
| `-e`, `--end` | Last port | `1024` |
| `-t`, `--timeout` | Seconds to wait per port | `0.5` |
| `-w`, `--workers` | Number of concurrent threads | `100` |

Features: TCP connect scanning, service name lookup, input validation, handling of unresolvable hosts and Ctrl+C, and sockets that are always closed properly.

**Checking specific ports**

```
python3 check_ports.py
python3 check_ports.py <host>
```

Reports each of ports 21, 22, 80 and 443 as `open`, `closed` or `filtered`.

**Demo:** start `server.py`, then run `python3 port_scanner.py 127.0.0.1 -s 65400 -e 65500`. Port 65432 is reported as open.

## Ethical Use

Only scan hosts you own or have explicit permission to test. Scanning other systems without authorization may be illegal. `scanme.nmap.org` is a host provided for practice scanning.

## Author

Lazaro R. Angulo - CYB 333 Security Automation - Nov 28, 2026
