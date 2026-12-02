import socket
import threading

HOST = "127.0.0.1"
PORT = 8080

clients: list[socket.socket] = []
nicknames: list[str] = []

def broadcast(data: bytes) -> None:
    for client in clients:
        client.send(data)

def handle_client(client: socket.socket) -> None:
    try:
        message = client.recv(1024)
        broadcast(message)
    
    except Exception as e:
        print(e)

        index = clients.index(client)
        clients.remove(client)
        client.close()

        nickname = nicknames[index]
        broadcast(f"{nickname} left the chat!".encode("utf-8"))
        nicknames.remove(nickname)

def receive(server: socket.socket) -> None:
    try:
        while True:
            try:
                client, address = server.accept()
            except TimeoutError:
                continue

            print(f"Connected with {address}")

            client.send("NICK".encode("utf-8"))
            nickname = client.recv(1024).decode("utf-8")
            nicknames.append(nickname)
            clients.append(client)

            print(f"they called themself {nickname}")
            broadcast(f"{nickname} join the chat!".encode("utf-8"))
            client.send("Connected to the server!".encode("utf-8"))

            thread = threading.Thread(target=handle_client, args=(client,))
            thread.start()

    except KeyboardInterrupt:
        server.close()

def run(host: str = HOST, port: int = PORT) -> None:
    print(f"running server on {host}:{port}")

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.settimeout(5.0)
    server.bind((host, port))
    server.listen()

    receive(server)

if __name__ == "__main__":
    run()
