from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "mi_clave_secreta"

# ----------------------------
# BASE DE DATOS
# ----------------------------
conexion = sqlite3.connect('ventas.db')
cursor = conexion.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT,
    adeudo REAL,
    abono REAL,
    restante REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT UNIQUE,
    password TEXT
)
''')


conexion.commit()
conexion.close()


# ----------------------------
# LOGIN
# ----------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        usuario = request.form['usuario'].strip()
        password = request.form['password'].strip()

        conexion = sqlite3.connect('ventas.db')
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM usuarios WHERE usuario=? AND password=?",
            (usuario, password)
        )

        user = cursor.fetchone()
        conexion.close()

        if user:
            session['user'] = usuario
            return redirect('/')
        else:
            return "Usuario o contraseña incorrectos"

    return '''
    <h2>Login</h2>
    <form method="POST">
        <input type="text" name="usuario" placeholder="Usuario"><br><br>
        <input type="password" name="password" placeholder="Contraseña"><br><br>
        <button type="submit">Entrar</button>
    </form>
    '''

# ----------------------------
# LOGOUT
# ----------------------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')


# ----------------------------
# INICIO (PROTEGIDO)
# ----------------------------
@app.route('/')
def inicio():

    if 'user' not in session:
        return redirect('/login')

    buscar = request.args.get('buscar')

    conexion = sqlite3.connect('ventas.db')
    cursor = conexion.cursor()

    if buscar:
        cursor.execute("""
        SELECT * FROM clientes
        WHERE cliente LIKE ?
        """, ('%' + buscar + '%',))
    else:
        cursor.execute("SELECT * FROM clientes")

    clientes = cursor.fetchall()
    conexion.close()

    return render_template('index.html', clientes=clientes)


# ----------------------------
# GUARDAR
# ----------------------------
@app.route('/guardar', methods=['POST'])
def guardar():

    cliente = request.form['cliente']
    adeudo = float(request.form['adeudo'])
    abono = float(request.form['abono'])

    restante = adeudo - abono

    conexion = sqlite3.connect('ventas.db')
    cursor = conexion.cursor()

    cursor.execute('''
    INSERT INTO clientes (cliente, adeudo, abono, restante)
    VALUES (?, ?, ?, ?)
    ''', (cliente, adeudo, abono, restante))

    conexion.commit()
    conexion.close()

    return redirect('/')


# ----------------------------
# ELIMINAR
# ----------------------------
@app.route('/eliminar/<int:id>')
def eliminar(id):

    conexion = sqlite3.connect('ventas.db')
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM clientes WHERE id = ?", (id,))

    conexion.commit()
    conexion.close()

    return redirect('/')


# ----------------------------
# EDITAR
# ----------------------------
@app.route('/editar/<int:id>')
def editar(id):

    conexion = sqlite3.connect('ventas.db')
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM clientes WHERE id = ?", (id,))
    cliente = cursor.fetchone()

    conexion.close()

    return f'''
    <h1>Editar Cliente</h1>

    <form action="/actualizar/{cliente[0]}" method="POST">

        Cliente:
        <input type="text" name="cliente" value="{cliente[1]}"><br><br>

        Adeudo:
        <input type="number" name="adeudo" value="{cliente[2]}"><br><br>

        Abono:
        <input type="number" name="abono" value="{cliente[3]}"><br><br>

        <button type="submit">Actualizar</button>

    </form>
    '''


# ----------------------------
# ACTUALIZAR
# ----------------------------
@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):

    cliente = request.form['cliente']
    adeudo = float(request.form['adeudo'])
    abono = float(request.form['abono'])

    restante = adeudo - abono

    conexion = sqlite3.connect('ventas.db')
    cursor = conexion.cursor()

    cursor.execute("""
    UPDATE clientes
    SET cliente = ?, adeudo = ?, abono = ?, restante = ?
    WHERE id = ?
    """, (cliente, adeudo, abono, restante, id))

    conexion.commit()
    conexion.close()

    return redirect('/')


# ----------------------------
# EJECUTAR
# ----------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    import os

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)