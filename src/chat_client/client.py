import socket
import threading

HOST = "127.0.0.1"
PORT = 8080

connected = threading.Event()
connected.clear()

def receive(client: socket.socket, nickname: str) -> None:
    while True:
        try:
            message = client.recv(1024).decode("utf-8")
            if message == "NICK":
                client.send(nickname.encode("utf-8"))
                connected.set()
            else:
                print(message)

        except ConnectionResetError:
            print("Disconnect from server")
            client.close()
            break

def write(client: socket.socket, nickname: str) -> None:
    connected.wait()
    while True:
        text = input("")
        if text.lower() == "quit":
            client.close()
            break

        if text.strip():
            message = f"{nickname}: {text}"
            client.send(message.encode("utf-8"))

def connect(host: str = HOST, port: int = PORT) -> None:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))

    nickname = input("Choose your nickname: ")

    threading.Thread(
        target=receive,
        args=(client, nickname),
        daemon=True
    ).start()
    write(client, nickname)

if __name__ == "__main__":
    connect()