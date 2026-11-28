"""
Two-way chat client (turn-based).
You type a message -> the server operator reads it and types a reply.
Type 'quit' to end the chat.
"""
import socket

HOST = "127.0.0.1"
PORT = 65432


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        try:
            client.connect((HOST, PORT))
        except ConnectionRefusedError:
            print("[CLIENT] Could not connect. Is the server running?")
            return

        print(f"[CLIENT] Connected to {HOST}:{PORT}. Type 'quit' to exit.")

        while True:
            message = input("You (client): ")
            if not message:
                continue

            client.sendall(message.encode("utf-8"))
            if message.strip().lower() == "quit":
                break

            print("[CLIENT] Waiting for the server's reply...")
            reply = client.recv(1024)
            if not reply:
                print("[CLIENT] Server closed the connection.")
                break

            text = reply.decode("utf-8")
            print(f"Server: {text}")
            if text.strip().lower() == "quit":
                break

    print("[CLIENT] Chat ended.")


if __name__ == "__main__":
    main()
