import socket
import threading
import mysql.connector
from pymongo import MongoClient
from datetime import datetime

# 🔹 MySQL
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="chat_db"
)
cursor = db.cursor()

# 🔹 MongoDB
mongo_client = MongoClient("mongodb://localhost:27017/")
mongo_db = mongo_client["chat_db"]
coleccion = mongo_db["usuarios"]

HOST = '0.0.0.0'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()

print("Servidor multiusuario escuchando...")

clientes = []

# 🔥 enviar mensaje a todos
def broadcast(mensaje, conn):
    for cliente in clientes:
        if cliente != conn:
            try:
                cliente.sendall(mensaje)
            except:
                clientes.remove(cliente)

# 🔥 manejar cada cliente
def manejar_cliente(conn, addr):
    print(f"Nuevo cliente conectado: {addr}")
    clientes.append(conn)

    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break

            mensaje = data.decode()
            print(f"{addr}: {mensaje}")

            id_usuario = 1

            # 🐬 Guardar en MySQL
            sql = "INSERT INTO mensajes (id_usuario, contenido) VALUES (%s, %s)"
            cursor.execute(sql, (id_usuario, mensaje))
            db.commit()

            # 🍃 Guardar en Mongo
            coleccion.update_one(
                {"nombre": "Alex"},
                {
                    "$push": {
                        "mensajes": {
                            "contenido": mensaje,
                            "fecha": datetime.now()
                        }
                    }
                }
            )

            # 🔥 reenviar a todos
            broadcast(mensaje.encode(), conn)

        except:
            break

    print(f"Cliente desconectado: {addr}")
    clientes.remove(conn)
    conn.close()

# 🔁 aceptar múltiples clientes
while True:
    conn, addr = server.accept()
    hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
    hilo.start()
