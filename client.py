import socket
import threading

HOST = 'localhost'
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

nombre = input("Ingresa tu nombre: ")

# 🔥 recibir mensajes
def recibir():
    while True:
        try:
            mensaje = client.recv(1024).decode()
            print("\n" + mensaje)
        except:
            break

# 🔥 enviar mensajes
def enviar():
    while True:
        mensaje = input()
        mensaje_final = f"{nombre}: {mensaje}"
        client.sendall(mensaje_final.encode())

# hilos
threading.Thread(target=recibir).start()
threading.Thread(target=enviar).start()
