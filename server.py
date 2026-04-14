import socket
import mysql.connector
from pymongo import MongoClient
from datetime import datetime

# 🔹 MySQL conexión
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",  # tu contraseña
    database="chat_db"
)
cursor = db.cursor()

# 🔹 MongoDB conexión
mongo_client = MongoClient("mongodb://localhost:27017/")
mongo_db = mongo_client["chat_db"]
coleccion = mongo_db["usuarios"]

HOST = '0.0.0.0'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Servidor escuchando...")

conn, addr = server.accept()
print("Conectado por", addr)

while True:
    data = conn.recv(1024)
    if not data:
        break

    mensaje = data.decode()
    print("Mensaje:", mensaje)

    # 🔥 IMPORTANTE: usamos id_usuario = 1 (el que ya creaste)
    id_usuario = 1

    # 🐬 Guardar en MySQL
    sql = "INSERT INTO mensajes (id_usuario, contenido) VALUES (%s, %s)"
    cursor.execute(sql, (id_usuario, mensaje))
    db.commit()

    # 🍃 Guardar en MongoDB (estructura como la tuya)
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

    conn.sendall(data)

conn.close()
