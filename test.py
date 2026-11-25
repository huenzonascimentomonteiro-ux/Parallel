
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("127.0.0.1", 5000))
server.listen()

print("Waiting for a connection...")

connection, address = server.accept()

print("Connected by:", address)

message = connection.recv(1024)

print("Received:", message.decode())

connection.sendall(b"Hello from server!")

connection.close()
server.close()
