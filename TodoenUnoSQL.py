import sqlite3

class Proveedor:
    cont = 0
    def __init__(self, nombre, direccion, telefono, email, razonSocial, pais, idioma, precio):
        self.__nombre = nombre
        self.__direccion = direccion
        self.__telefono = telefono
        self.__email = email
        self.__idioma = idioma
        self.__precio = precio
        self.__razonSocial = razonSocial
        self.__pais = pais
        Proveedor.cont += 1
        self.__codigo = Proveedor.cont
    
    def __str__(self):
        return f"""ID:: {self.__codigo}
Nombre: {self.__nombre}
Direccion: {self.__direccion}
Telefono: {self.__telefono}
Email: {self.__email}
Razon Social: {self.__razonSocial}
Pais: {self.__pais}
Idioma: {self.__idioma}
Precio: {self.__precio}"""

    @property
    def codigo(self):
        return self.__codigo
    
    @property
    def nombre(self):
        return self.__nombre
    @nombre.setter
    def nombre(self, nombre):
        self.__nombre = nombre

    @property
    def direccion(self):
        return self.__direccion
    @direccion.setter
    def direccion(self, direccion):
        self.__direccion = direccion

    @property
    def telefono(self):
        return self.__telefono
    @telefono.setter
    def telefono(self, telefono):
        self.__telefono = telefono

    @property
    def email(self):
        return self.__email
    @email.setter
    def email(self, email):
        self.__email = email

    @property
    def idioma(self):
        return self.__idioma
    @idioma.setter
    def idioma(self, idioma):
        self.__idioma = idioma

    @property
    def precio(self):
        return self.__precio
    @precio.setter
    def precio(self, precio):
        self.__precio = precio

    @property
    def razonSocial(self):
        return self.__razonSocial
    @razonSocial.setter
    def razonSocial(self, razonSocial):
        self.__razonSocial = razonSocial

    @property
    def pais(self):
        return self.__pais
    @pais.setter
    def pais(self, pais):
        self.__pais = pais

# Conexión a la base de datos
conn = sqlite3.connect("datos.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS proveedores (
        codigo INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT,
        direccion TEXT,
        telefono TEXT,
        email TEXT,
        razonSocial TEXT,
        pais TEXT,
        idioma TEXT,
        precio TEXT      
    )
""")

def annadirProveedor():
    nombre = input("Nombre:")
    direccion = input("Dirección:")
    telefono = input("Teléfono:")
    email = input("Email:")
    razonSocial = input("Tipo de proveedor:")
    pais = input("País:")
    idioma = input("Idioma:")
    precio = input("Precio:")
    cursor.execute("INSERT INTO proveedores (nombre, direccion, telefono, email, razonSocial, pais, idioma, precio) VALUES (?,?,?,?,?,?,?,?)", (nombre, direccion, telefono, email, razonSocial, pais, idioma, precio))
    conn.commit()

def borrarProveedor(codigo):
    cursor.execute("DELETE FROM proveedores WHERE codigo = ?", (codigo,))
    conn.commit()
    print(f"Proveedor con código {codigo} eliminado correctamente.")

def mostrarTodosLosProveedores():
    cursor.execute("SELECT * FROM proveedores")
    proveedores = cursor.fetchall()
    
    if not proveedores:
        print("No hay proveedores en la base de datos.")
        return
    
    for proveedor in proveedores:
        print(f"ID: {proveedor[0]}, Nombre: {proveedor[1]}, Dirección: {proveedor[2]}, Teléfono: {proveedor[3]}, Email: {proveedor[4]}, Razón Social: {proveedor[5]}, País: {proveedor[6]}, Idioma: {proveedor[7]}, Precio: {proveedor[8]}")

def modificarProveedor(codigo):
    cursor.execute("SELECT * FROM proveedores WHERE codigo = ?", (codigo,))
    proveedor = cursor.fetchone()

    if not proveedor:
        print("Proveedor no encontrado.")
        return

    nombre = input(f"Nombre ({proveedor[1]}): ") or proveedor[1]
    direccion = input(f"Dirección ({proveedor[2]}): ") or proveedor[2]
    telefono = input(f"Teléfono ({proveedor[3]}): ") or proveedor[3]
    email = input(f"Email ({proveedor[4]}): ") or proveedor[4]
    razonSocial = input(f"Tipo de proveedor ({proveedor[5]}): ") or proveedor[5]
    pais = input(f"País ({proveedor[6]}): ") or proveedor[6]
    idioma = input(f"Idioma ({proveedor[7]}): ") or proveedor[7]
    precio = input(f"Precio ({proveedor[8]}): ") or proveedor[8]

    cursor.execute("""
        UPDATE proveedores 
        SET nombre = ?, direccion = ?, telefono = ?, email = ?, razonSocial = ?, pais = ?, idioma = ?, precio = ?
        WHERE codigo = ?
    """, (nombre, direccion, telefono, email, razonSocial, pais, idioma, precio, codigo))

    conn.commit()
    print(f"Proveedor con código {codigo} modificado correctamente.")

def consultarProveedor(codigo):
    cursor.execute("SELECT * FROM proveedores WHERE codigo = ?", (codigo,))
    proveedor = cursor.fetchone()
    
    if not proveedor:
        print("No hay proveedores en la base de datos.")
        return
    
    print(f"ID: {proveedor[0]}, Nombre: {proveedor[1]}, Dirección: {proveedor[2]}, Teléfono: {proveedor[3]}, Email: {proveedor[4]}, Razón Social: {proveedor[5]}, País: {proveedor[6]}, Idioma: {proveedor[7]}, Precio: {proveedor[8]}")

# Asegurarse de cerrar la conexión cuando se termine
import atexit
def cerrarConexion():
    conn.close()
atexit.register(cerrarConexion)
