"""
Basic TCP client.
Connects to the server, sends what you type, and prints the reply.
Type 'quit' to disconnect.
"""
import socket

HOST = "127.0.0.1"   # must match the server's address
PORT = 65432         # must match the server's port


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        try:
            client.connect((HOST, PORT))
        except ConnectionRefusedError:
            print("[CLIENT] Could not connect. Is the server running?")
            return

        print(f"[CLIENT] Connected to {HOST}:{PORT}. Type 'quit' to exit.")

        while True:
            message = input("You: ")
            if not message:
                continue

            client.sendall(message.encode("utf-8"))
            reply = client.recv(1024)
            print(f"[SERVER] {reply.decode('utf-8')}")

            if message.strip().lower() == "quit":
                break

    print("[CLIENT] Connection closed.")


if __name__ == "__main__":
    main()
