import select
import socket
import threading

class Server:
    def __init__(self, host='127.0.0.1', port=12345):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(5)
        self.clients = []

    def handle_client(self, client_socket):
        while True:
            try:
                readable, writable, errored = select.select([client_socket], [], [], 0)
                if client_socket in readable:
                    data = client_socket.recv(1024)
                    if data:
                        print(f"Client: {data.decode()}")
                        client_socket.sendall(data)
                    else:
                        self.clients.remove(client_socket)
                        client_socket.close()
                        break
            except Exception as e:
                self.clients.remove(client_socket)
                client_socket.close()
                break

    def start(self):
        while True:
            try:
                client_socket, address = self.server_socket.accept()
                self.clients.append(client_socket)
                threading.Thread(target=self.handle_client, args=(client_socket,)).start()
            except Exception as e:
                pass

if __name__ == "__main__":
    server = Server()
    server.start()
```

Kodda quyidagilar mavjud:

- `Server` klassi yaratilib, unda server host va porti belgilanadi.
- `handle_client` metodi yaratilib, u client bilan aloqa qiladi va uning ma'lumotlarini qabul qiladi.
- `start` metodi yaratilib, u serverni ishga tushiradi va clientlarni qabul qiladi.
- `select` yordamida non-blocking server yaratilib, u clientlarni qabul qiladi va ular bilan aloqa qiladi.
