import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def receive_messages(client: socket.socket) -> None:
    while True:
        try:
            message = client.recv(2048).decode("utf-8")
            if not message:
                break
            print(message, end="")
        except OSError:
            break


def main() -> None:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    name = input("Tu nombre: ").strip() or "Usuario"
    client.send(name.encode("utf-8"))

    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()

    while True:
        message = input()
        if message.lower() == "/salir":
            client.send(message.encode("utf-8"))
            break
        client.send(message.encode("utf-8"))

    client.close()


if __name__ == "__main__":
    main()
