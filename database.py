import sqlite3

conexion = sqlite3.connect("restaurante.db")
cursor = conexion.cursor()
def conectar():
    conn = sqlite3.connect("restaurante.db", timeout=30)
    conn.row_factory = sqlite3.Row
    return conn

# ---------------- PRODUCTOS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS productos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio REAL NOT NULL
)
""")

# ---------------- ADMIN ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS admin(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# INSERT ADMIN SOLO SI NO EXISTE
cursor.execute("SELECT * FROM admin WHERE usuario=?", ("Restaurantelsabor@",))
existe = cursor.fetchone()

if not existe:
    cursor.execute("""
        INSERT INTO admin(usuario, password)
        VALUES (?, ?)
    """, ("Restaurantelsabor@", "1234"))

# ---------------- CLIENTES ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT NOT NULL
)
""")

# ---------------- SERVICIOS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS servicios(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    precio REAL NOT NULL
)
""")
# ---------------- USUARIOS ----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT NOT NULL,
    correo TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")
conexion.commit()
conexion.close()

print("✅ Base de datos creada correctamente")