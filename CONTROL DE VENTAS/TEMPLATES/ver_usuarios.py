import sqlite3

conexion = sqlite3.connect('ventas.db')
cursor = conexion.cursor()

cursor.execute("SELECT * FROM usuarios")
usuarios = cursor.fetchall()

print(usuarios)

conexion.close()