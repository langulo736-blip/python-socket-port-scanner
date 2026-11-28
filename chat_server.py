"""
Two-way chat server (turn-based).
Client sends a message -> you read it here -> you type a reply.
Type 'quit' to end the chat.
"""
import socket

HOST = "127.0.0.1"
PORT = 65432


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"[SERVER] Waiting for a client on {HOST}:{PORT} ...")

        conn, addr = server.accept()
        with conn:
            print(f"[SERVER] Connected by {addr}. Waiting for the client's message...")
            while True:
                data = conn.recv(1024)
                if not data:
                    print("[SERVER] Client disconnected.")
                    break

                message = data.decode("utf-8")
                print(f"Client: {message}")
                if message.strip().lower() == "quit":
                    break

                reply = input("You (server): ")
                conn.sendall(reply.encode("utf-8"))
                if reply.strip().lower() == "quit":
                    break

    print("[SERVER] Chat ended.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[SERVER] Stopped by user.")
