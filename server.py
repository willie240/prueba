import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

clients = []
client_names = {}


def broadcast(message: str, sender_socket=None) -> None:
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode("utf-8"))
            except OSError:
                remove_client(client)


def remove_client(client: socket.socket) -> None:
    if client in clients:
        clients.remove(client)
    name = client_names.pop(client, "Un usuario")
    if name:
        broadcast(f"{name} salió del chat.\n")
    client.close()


def handle_client(client: socket.socket, address) -> None:
    try:
        name = client.recv(1024).decode("utf-8").strip() or f"Usuario-{address[1]}"
        client_names[client] = name
        clients.append(client)
        client.send(f"Bienvenido, {name}. Escribe /salir para abandonar.\n".encode("utf-8"))
        broadcast(f"{name} se unió al chat.\n")

        while True:
            message = client.recv(2048)
            if not message:
                break
            text = message.decode("utf-8").strip()
            if not text:
                continue
            if text.lower() == "/salir":
                break
            broadcast(f"{name}: {text}\n")
    except ConnectionResetError:
        pass
    finally:
        remove_client(client)


def main() -> None:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"Servidor de chat activo en {HOST}:{PORT}")

    while True:
        client, address = server.accept()
        print(f"Nueva conexión desde {address[0]}:{address[1]}")
        threading.Thread(target=handle_client, args=(client, address), daemon=True).start()


if __name__ == "__main__":
    main()
