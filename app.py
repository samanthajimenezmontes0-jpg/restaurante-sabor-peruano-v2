import sqlite3
from flask import Flask, render_template, redirect, request, session

app = Flask(__name__)
app.secret_key = "restaurante123"


# ---------------- CONEXIÓN ----------------
def conectar():
    conn = sqlite3.connect(
        "restaurante.db",
        timeout=30,
        check_same_thread=False
    )
    conn.row_factory = sqlite3.Row
    return conn


# ---------------- HOME ----------------
@app.route('/')
def inicio():
    carrito = session.get('carrito', [])
    return render_template('index.html', cantidad=len(carrito))


@app.route('/contacto')
def contacto():
    return render_template('contacto.html')


# ---------------- LOGIN ADMIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    error = None

    if request.method == 'POST':

        usuario = request.form['usuario']
        password = request.form['password']

        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM admin
            WHERE usuario=? AND password=?
        """, (usuario, password))

        admin = cursor.fetchone()
        conexion.close()

        if admin:
            session['admin'] = usuario
            return redirect('/admin')
        else:
            error = "Usuario o contraseña incorrectos"

    return render_template('login.html', error=error)


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()   # elimina toda la sesión
    return redirect('/login')


# ---------------- ADMIN ----------------
@app.route('/admin')
def admin():

    if 'admin' not in session:
        return redirect('/login')

    return render_template('admin.html')


# ---------------- CARRITO ----------------
@app.route('/carrito')
def ver_carrito():
    carrito = session.get('carrito', [])
    return render_template('carrito.html', carrito=carrito)


@app.route('/agregar/<nombre>/<precio>')
def agregar(nombre, precio):

    if 'carrito' not in session:
        session['carrito'] = []

    session['carrito'].append({
        "nombre": nombre,
        "precio": float(precio)
    })

    session.modified = True

    return redirect('/#menu')


@app.route('/vaciar')
def vaciar():
    session['carrito'] = []
    return redirect('/carrito')


# ---------------- CRUD PRODUCTOS ----------------
@app.route('/productos')
def productos():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    conexion.close()

    return render_template('productos.html', productos=productos)


@app.route('/agregar_producto', methods=['POST'])
def agregar_producto():

    nombre = request.form['nombre']
    precio = request.form['precio']

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos(nombre, precio)
        VALUES (?, ?)
    """, (nombre, precio))

    conexion.commit()
    conexion.close()

    return redirect('/productos')


@app.route('/eliminar_producto/<int:id>')
def eliminar_producto(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM productos WHERE id=?", (id,))

    conexion.commit()
    conexion.close()

    return redirect('/productos')


@app.route('/editar_producto/<int:id>')
def editar_producto(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos WHERE id=?", (id,))
    producto = cursor.fetchone()

    conexion.close()

    return render_template('editar_producto.html', producto=producto)


@app.route('/actualizar_producto/<int:id>', methods=['POST'])
def actualizar_producto(id):

    nombre = request.form['nombre']
    precio = request.form['precio']

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET nombre=?, precio=?
        WHERE id=?
    """, (nombre, precio, id))

    conexion.commit()
    conexion.close()

    return redirect('/productos')


# ---------------- CLIENTES ----------------
@app.route('/clientes')
def clientes():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()

    conexion.close()

    return render_template('clientes.html', clientes=clientes)


@app.route('/agregar_cliente', methods=['POST'])
def agregar_cliente():

    nombre = request.form['nombre']
    telefono = request.form['telefono']

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO clientes(nombre, telefono)
        VALUES (?, ?)
    """, (nombre, telefono))

    conexion.commit()
    conexion.close()

    return redirect('/clientes')


@app.route('/eliminar_cliente/<int:id>')
def eliminar_cliente(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM clientes WHERE id=?", (id,))

    conexion.commit()
    conexion.close()

    return redirect('/clientes')


@app.route('/editar_cliente/<int:id>')
def editar_cliente(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM clientes WHERE id=?", (id,))
    cliente = cursor.fetchone()

    conexion.close()

    return render_template('editar_cliente.html', cliente=cliente)


@app.route('/actualizar_cliente/<int:id>', methods=['POST'])
def actualizar_cliente(id):

    nombre = request.form['nombre']
    telefono = request.form['telefono']

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE clientes
        SET nombre=?, telefono=?
        WHERE id=?
    """, (nombre, telefono, id))

    conexion.commit()
    conexion.close()

    return redirect('/clientes')


# ---------------- SERVICIOS ----------------
@app.route('/servicios')
def servicios():

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM servicios")
    servicios = cursor.fetchall()

    conexion.close()

    return render_template('servicios.html', servicios=servicios)


@app.route('/agregar_servicio', methods=['POST'])
def agregar_servicio():

    nombre = request.form['nombre']
    precio = request.form['precio']

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO servicios(nombre, precio)
        VALUES (?, ?)
    """, (nombre, precio))

    conexion.commit()
    conexion.close()

    return redirect('/servicios')


@app.route('/eliminar_servicio/<int:id>')
def eliminar_servicio(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM servicios WHERE id=?", (id,))

    conexion.commit()
    conexion.close()

    return redirect('/servicios')


@app.route('/editar_servicio/<int:id>')
def editar_servicio(id):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM servicios WHERE id=?", (id,))
    servicio = cursor.fetchone()

    conexion.close()

    return render_template('editar_servicio.html', servicio=servicio)


@app.route('/actualizar_servicio/<int:id>', methods=['POST'])
def actualizar_servicio(id):

    nombre = request.form['nombre']
    precio = request.form['precio']

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE servicios
        SET nombre=?, precio=?
        WHERE id=?
    """, (nombre, precio, id))

    conexion.commit()
    conexion.close()

    return redirect('/servicios')
@app.route('/promociones')
def promociones():
    return render_template('promociones.html')
@app.route('/registro', methods=['GET', 'POST'])
def registro():

    if request.method == 'POST':

        nombre = request.form['nombre']
        telefono = request.form['telefono']
        correo = request.form['correo']
        password = request.form['password']

        try:
            conexion = conectar()
            cursor = conexion.cursor()

            cursor.execute("""
                INSERT INTO usuarios(nombre, telefono, correo, password)
                VALUES (?, ?, ?, ?)
            """, (nombre, telefono, correo, password))

            conexion.commit()

            return redirect('/login_usuario')

        except sqlite3.IntegrityError:
            return "El correo ya está registrado"

        except Exception as e:
            return f"Error: {e}"

        finally:
            conexion.close()

    return render_template('registro.html')

    
@app.route('/login_usuario', methods=['GET', 'POST'])
def login_usuario():

    if request.method == 'POST':

        correo = request.form['correo']
        password = request.form['password']

        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM usuarios
            WHERE correo=? AND password=?
        """, (correo, password))

        usuario = cursor.fetchone()

        conexion.close()

        if usuario:
            session['usuario'] = usuario['nombre']
            return redirect('/')
        else:
            return "Correo o contraseña incorrectos"

    return render_template('login_usuario.html')
@app.route('/logout_usuario')
def logout_usuario():
    session.pop('usuario', None)
    return redirect('/')


# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)