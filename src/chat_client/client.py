import socket
import threading

HOST = "127.0.0.1"
PORT = 8080

def receive(client: socket.socket, nickname: str) -> None:
    while True:
        try:
            message = client.recv(1024).decode("utf-8")
            if message == "NICK":
                client.send(nickname.encode("utf-8"))
            else:
                print(message)

        except OSError:
            print("An error occured! Disconnect from server")
            client.close()
            break

def write(client: socket.socket, nickname: str) -> None:
    while True:
        message = f"{nickname}: {input("")}"
        client.send(message.encode("utf-8"))

def connect(host: str = HOST, port: int = PORT) -> None:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))

    nickname = input("Choose your nickname: ")

    receive_thread = threading.Thread(target=receive, args=(client, nickname))
    receive_thread.run()

    write_thread = threading.Thread(target=write, args=(client, nickname))
    write_thread.run()

if __name__ == "__main__":
    connect()