import sqlite3

conexion = sqlite3.connect('ventas.db')
cursor = conexion.cursor()

cursor.execute("INSERT INTO usuarios (usuario, password) VALUES (?, ?)",
               ("admin", "1234"))

conexion.commit()
conexion.close()

print("usuario creado")