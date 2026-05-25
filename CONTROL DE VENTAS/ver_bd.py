import sqlite3

conexion = sqlite3.connect('ventas.db')
cursor = conexion.cursor()

print("\n=== CLIENTES ===")
cursor.execute("SELECT * FROM clientes")
clientes = cursor.fetchall()
for c in clientes:
    print(c)

print("\n=== USUARIOS ===")
cursor.execute("SELECT * FROM usuarios")
usuarios = cursor.fetchall()
for u in usuarios:
    print(u)

conexion.close()