import socket

HOST = 'localhost'
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

client.sendall(b'Hola servidor')
data = client.recv(1024)

print("Respuesta:", data.decode())

client.close()
