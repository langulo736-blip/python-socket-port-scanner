"""
Basic TCP server.
Listens for a client, prints each message it receives, and replies.
Type 'quit' from the client (or press Ctrl+C here) to stop.
"""
import socket

HOST = "127.0.0.1"   # localhost; use "0.0.0.0" to accept connections from other machines
PORT = 65432         # any free port above 1023


def main():
    # AF_INET = IPv4, SOCK_STREAM = TCP
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        # Allow quick restarts without "Address already in use" errors
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT} ...")

        conn, addr = server.accept()          # blocks until a client connects
        with conn:
            print(f"[SERVER] Connected by {addr}")
            while True:
                data = conn.recv(1024)        # receive up to 1024 bytes
                if not data:                  # empty bytes = client closed connection
                    print("[SERVER] Client disconnected.")
                    break

                message = data.decode("utf-8")
                print(f"[CLIENT] {message}")

                if message.strip().lower() == "quit":
                    conn.sendall(b"Goodbye!")
                    break

                conn.sendall(f"Server received: {message}".encode("utf-8"))

    print("[SERVER] Shut down.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[SERVER] Stopped by user.")
