import math
from Proveedor import Proveedor
import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

ventana = tk.Tk()
ventana.geometry("600x900")
ventana.title("Agenda de Proveedores")

# Configuración de estilos
style = ttk.Style()
style.configure("TLabel", font=("Helvetica", 12))
style.configure("TButton", font=("Helvetica", 12))
style.configure("TEntry", font=("Helvetica", 12))

conn = sqlite3.connect("datos.db")
cursor = conn.cursor()
cursor.execute("""
    create table if not exists proveedores (
        codigo integer primary key autoincrement,
        nombre text,
        direccion text,
        telefono text,
        email text,
        razonSocial text,
        pais text,
        idioma text,
        precio text
    )
""")

# Función para volver a la pantalla principal
def ventanaPrincipal():
    for widget in ventana.winfo_children():
        widget.destroy()

    # Agregar contenido de la pantalla principal
    etiquetaTitulo = ttk.Label(ventana, text="Agenda de Proveedores", style="TLabel")
    etiquetaTitulo.pack(pady=20)

    # Botones para las acciones
    botAnnadir = ttk.Button(ventana, text="Añadir Proveedor", command=annadirProveedor)
    botAnnadir.pack(pady=5)
    botBorrar = ttk.Button(ventana, text="Borrar Proveedor", command=borrarProveedor)
    botBorrar.pack(pady=5)
    botModificar = ttk.Button(ventana, text="Modificar Proveedor", command=modificarProveedor)
    botModificar.pack(pady=5)
    botConsultar = ttk.Button(ventana, text="Consultar Proveedor", command=consultarCualquierProveedor)
    botConsultar.pack(pady=5)
    botSalir = ttk.Button(ventana, text="Salir", command=ventana.quit)
    botSalir.pack(pady=5)

    etiquetaFooter = ttk.Label(ventana, text="Powered by Rubén Calero", style="TLabel")
    etiquetaFooter.pack(side=tk.BOTTOM, pady=10)

# Función para añadir un proveedor
def annadirProveedor():
    for elemento in ventana.winfo_children():
        elemento.destroy()

    # Crear el formulario de proveedor
    tituloLabel = ttk.Label(ventana, text="Ingresa los datos del nuevo proveedor:", style="TLabel")
    tituloLabel.pack(pady=10)

    nombreLabel = ttk.Label(ventana, text="Nombre:", style="TLabel")
    nombreLabel.pack(pady=5)
    nombreCajaTexto = ttk.Entry(ventana, style="TEntry")
    nombreCajaTexto.pack(pady=5)

    direccionLabel = ttk.Label(ventana, text="Dirección:", style="TLabel")
    direccionLabel.pack(pady=5)
    direccionCajaTexto = ttk.Entry(ventana, style="TEntry")
    direccionCajaTexto.pack(pady=5)

    telefonoLabel = ttk.Label(ventana, text="Teléfono:", style="TLabel")
    telefonoLabel.pack(pady=5)
    telefonoCajaTexto = ttk.Entry(ventana, style="TEntry")
    telefonoCajaTexto.pack(pady=5)

    emailLabel = ttk.Label(ventana, text="Email:", style="TLabel")
    emailLabel.pack(pady=5)
    emailCajaTexto = ttk.Entry(ventana, style="TEntry")
    emailCajaTexto.pack(pady=5)

    razonSocialLabel = ttk.Label(ventana, text="Razón Social:", style="TLabel")
    razonSocialLabel.pack(pady=5)
    razonSocialCajaTexto = ttk.Entry(ventana, style="TEntry")
    razonSocialCajaTexto.pack(pady=5)

    paisLabel = ttk.Label(ventana, text="País:", style="TLabel")
    paisLabel.pack(pady=5)
    paisCajaTexto = ttk.Entry(ventana, style="TEntry")
    paisCajaTexto.pack(pady=5)

    idiomaLabel = ttk.Label(ventana, text="Idioma:", style="TLabel")
    idiomaLabel.pack(pady=5)
    idiomaCajaTexto = ttk.Entry(ventana, style="TEntry")
    idiomaCajaTexto.pack(pady=5)

    precioLabel = ttk.Label(ventana, text="Precio:", style="TLabel")
    precioLabel.pack(pady=5)
    precioCajaTexto = ttk.Entry(ventana, style="TEntry")
    precioCajaTexto.pack(pady=5)

    # Función para guardar los datos
    def guardarDatos():
        nombre = nombreCajaTexto.get().strip().upper()
        direccion = direccionCajaTexto.get().strip().upper()
        telefono = telefonoCajaTexto.get().strip().upper()
        email = emailCajaTexto.get().strip().upper()
        razonSocial = razonSocialCajaTexto.get().strip().upper()
        pais = paisCajaTexto.get().strip().upper()
        idioma = idiomaCajaTexto.get().strip().upper()
        precio = precioCajaTexto.get()

        # Guardar en la base de datos
        cursor.execute("INSERT INTO proveedores (nombre, direccion, telefono, email, razonSocial, pais, idioma, precio) VALUES (?,?,?,?,?,?,?,?)",
                    (nombre, direccion, telefono, email, razonSocial, pais, idioma, precio))
        conn.commit()

        # Mostrar mensaje de éxito
        messagebox.showinfo("Éxito", "Proveedor guardado correctamente!")

        # Limpiar los campos
        nombreCajaTexto.delete(0, tk.END)
        direccionCajaTexto.delete(0, tk.END)
        telefonoCajaTexto.delete(0, tk.END)
        emailCajaTexto.delete(0, tk.END)
        razonSocialCajaTexto.delete(0, tk.END)
        paisCajaTexto.delete(0, tk.END)
        idiomaCajaTexto.delete(0, tk.END)
        precioCajaTexto.delete(0, tk.END)

    # Botón para guardar los datos
    botonEnviar = ttk.Button(ventana, text="Guardar", command=guardarDatos)
    botonEnviar.pack(pady=10)

    # Botón para volver a la pantalla principal
    def volverAtras():
        ventanaPrincipal()

    botonVolver = ttk.Button(ventana, text="Volver", command=volverAtras)
    botonVolver.pack(pady=10)

# Función para borrar un proveedor
def borrarProveedor():
    for elemento in ventana.winfo_children():
        elemento.destroy()

    # Crear el formulario de proveedor
    tituloLabel = ttk.Label(ventana, text="Borrar proveedor:", style="TLabel")
    tituloLabel.pack(pady=10)

    idLabel = ttk.Label(ventana, text="ID del proveedor:", style="TLabel")
    idLabel.pack(pady=5)
    idCajaTexto = ttk.Entry(ventana, style="TEntry")
    idCajaTexto.pack(pady=5)

    # Función para borrar los datos
    def borrarDatos():
        id = idCajaTexto.get().strip()

        # Guardar en la base de datos
        cursor.execute("DELETE FROM proveedores WHERE codigo = ?", (id,))
        conn.commit()

        # Mostrar mensaje de éxito
        messagebox.showinfo("Éxito", "Proveedor eliminado correctamente.")

        # Limpiar los campos
        idCajaTexto.delete(0, tk.END)

    # Botón para guardar los datos
    botonEnviar = ttk.Button(ventana, text="Borrar", command=borrarDatos)
    botonEnviar.pack(pady=10)

    # Botón para volver a la pantalla principal
    def volverAtras():
        ventanaPrincipal()

    botonVolver = ttk.Button(ventana, text="Volver", command=volverAtras)
    botonVolver.pack(pady=10)

def consultarCualquierProveedor():
    for elemento in ventana.winfo_children():
        elemento.destroy()

    # Crear el formulario de búsqueda
    tituloLabel = ttk.Label(ventana, text="Buscar proveedor:", style="TLabel")
    tituloLabel.pack(pady=10)

    nombreLabel = ttk.Label(ventana, text="Nombre:", style="TLabel")
    nombreLabel.pack(pady=5)
    nombreCajaTexto = ttk.Entry(ventana, style="TEntry")
    nombreCajaTexto.pack(pady=5)

    razonSocialLabel = ttk.Label(ventana, text="Razón Social:", style="TLabel")
    razonSocialLabel.pack(pady=5)
    razonSocialCajaTexto = ttk.Entry(ventana, style="TEntry")
    razonSocialCajaTexto.pack(pady=5)

    paisLabel = ttk.Label(ventana, text="País:", style="TLabel")
    paisLabel.pack(pady=5)
    paisCajaTexto = ttk.Entry(ventana, style="TEntry")
    paisCajaTexto.pack(pady=5)

    idiomaLabel = ttk.Label(ventana, text="Idioma:", style="TLabel")
    idiomaLabel.pack(pady=5)
    idiomaCajaTexto = ttk.Entry(ventana, style="TEntry")
    idiomaCajaTexto.pack(pady=5)

    # Frame para los resultados y botones de paginación
    resultadosFrame = ttk.Frame(ventana)
    resultadosFrame.pack(pady=10)

    botonesFrame = ttk.Frame(ventana)
    botonesFrame.pack(pady=10)

    paginaActual = 0  # Página inicial
    proveedores = []  # Lista donde se guardarán los proveedores encontrados

    def buscarPorDatos():
        nonlocal paginaActual, proveedores
        nombre = nombreCajaTexto.get().strip().upper()
        razonSocial = razonSocialCajaTexto.get().strip().upper()
        pais = paisCajaTexto.get().strip().upper()
        idioma = idiomaCajaTexto.get().strip().upper()

        # Ejecutar consulta SQL
        cursor.execute(
            "SELECT * FROM proveedores WHERE nombre LIKE ? AND razonSocial LIKE ? AND pais LIKE ? AND idioma LIKE ?",
            (f"%{nombre}%", f"%{razonSocial}%", f"%{pais}%", f"%{idioma}%")
        )

        proveedores = cursor.fetchall()
        paginaActual = 0  # Reiniciar a la primera página al buscar
        mostrarPagina()

    def mostrarPagina():
        """Muestra los resultados de la página actual sin borrar toda la ventana."""
        for widget in resultadosFrame.winfo_children():
            widget.destroy()  # Limpiar resultados anteriores

        if not proveedores:
            ttk.Label(resultadosFrame, text="No se encontraron proveedores.", style="TLabel").pack()
            return

        itemsPorPagina = 1
        totalPaginas = math.ceil(len(proveedores) / itemsPorPagina)

        inicio = paginaActual * itemsPorPagina
        fin = inicio + itemsPorPagina
        proveedorMostrado = proveedores[inicio:fin]

        if proveedorMostrado:
            proveedor = proveedorMostrado[0]
            textoProveedor = (
                f"ID: {proveedor[0]}\n\n"
                f"Nombre: {proveedor[1]}\n\n"
                f"Dirección: {proveedor[2]}\n\n"
                f"Teléfono: {proveedor[3]}\n\n"
                f"Email: {proveedor[4]}\n\n"
                f"Razón Social: {proveedor[5]}\n\n"
                f"País: {proveedor[6]}\n\n"
                f"Idioma: {proveedor[7]}\n\n"
                f"Precio: {proveedor[8]}\n"
            ).upper()
            ttk.Label(resultadosFrame, text=textoProveedor, justify="left", style="TLabel").pack()

        etiquetaPagina.config(text=f"Página {paginaActual + 1} de {totalPaginas}")

        # Habilitar o deshabilitar botones según la página
        botonAnterior.config(state=tk.NORMAL if paginaActual > 0 else tk.DISABLED)
        botonSiguiente.config(state=tk.NORMAL if paginaActual < totalPaginas - 1 else tk.DISABLED)

    def anterior():
        """Cambia a la página anterior si es posible."""
        nonlocal paginaActual
        if paginaActual > 0:
            paginaActual -= 1
            mostrarPagina()

    def siguiente():
        """Cambia a la página siguiente si es posible."""
        nonlocal paginaActual
        if paginaActual < math.ceil(len(proveedores) / 1) - 1:
            paginaActual += 1
            mostrarPagina()

    # Botón para buscar
    botonEnviar = ttk.Button(ventana, text="Buscar", command=buscarPorDatos)
    botonEnviar.pack(pady=10)

    # Botón para volver
    def volverAtras():
        ventanaPrincipal()

    botonVolver = ttk.Button(ventana, text="Volver", command=volverAtras)
    botonVolver.pack(pady=10)

    # Botones de navegación
    botonAnterior = ttk.Button(botonesFrame, text="Anterior", command=anterior, state=tk.DISABLED)
    botonAnterior.pack(side=tk.LEFT, padx=10)

    etiquetaPagina = ttk.Label(botonesFrame, text="Página 0 de 0", style="TLabel")
    etiquetaPagina.pack(side=tk.LEFT)

    botonSiguiente = ttk.Button(botonesFrame, text="Siguiente", command=siguiente, state=tk.DISABLED)
    botonSiguiente.pack(side=tk.RIGHT, padx=10)

def modificarProveedor():
    # Limpiamos ventana
    for elemento in ventana.winfo_children():
        elemento.destroy()

    # Crear el formulario de proveedor
    tituloLabel = ttk.Label(ventana, text="Modificar Proveedor:", style="TLabel")
    tituloLabel.pack(pady=10)

    idLabel = ttk.Label(ventana, text="ID del proveedor:", style="TLabel")
    idLabel.pack(pady=5)
    idCajaTexto = ttk.Entry(ventana, style="TEntry")
    idCajaTexto.pack(pady=5)

    def pedirDatosAModificar():
        id = idCajaTexto.get().strip()
        cursor.execute("SELECT * FROM proveedores WHERE codigo = ?", (id,))
        proveedor = cursor.fetchone()

        if not proveedor:
            messagebox.showinfo("ERROR", "ID de proveedor no existe")
            return

        for elemento in ventana.winfo_children():
            elemento.destroy()

        # Montamos formulario de modificación
        tituloLabel = ttk.Label(ventana, text="Ingresa los datos del nuevo proveedor:", style="TLabel")
        tituloLabel.pack(pady=10)

        nombreLabel = ttk.Label(ventana, text="Nombre:", style="TLabel")
        nombreLabel.pack(pady=5)
        nombreCajaTexto = ttk.Entry(ventana, style="TEntry")
        nombreCajaTexto.pack(pady=5)

        direccionLabel = ttk.Label(ventana, text="Dirección:", style="TLabel")
        direccionLabel.pack(pady=5)
        direccionCajaTexto = ttk.Entry(ventana, style="TEntry")
        direccionCajaTexto.pack(pady=5)

        telefonoLabel = ttk.Label(ventana, text="Teléfono:", style="TLabel")
        telefonoLabel.pack(pady=5)
        telefonoCajaTexto = ttk.Entry(ventana, style="TEntry")
        telefonoCajaTexto.pack(pady=5)

        emailLabel = ttk.Label(ventana, text="Email:", style="TLabel")
        emailLabel.pack(pady=5)
        emailCajaTexto = ttk.Entry(ventana, style="TEntry")
        emailCajaTexto.pack(pady=5)

        razonSocialLabel = ttk.Label(ventana, text="Razón Social:", style="TLabel")
        razonSocialLabel.pack(pady=5)
        razonSocialCajaTexto = ttk.Entry(ventana, style="TEntry")
        razonSocialCajaTexto.pack(pady=5)

        paisLabel = ttk.Label(ventana, text="País:", style="TLabel")
        paisLabel.pack(pady=5)
        paisCajaTexto = ttk.Entry(ventana, style="TEntry")
        paisCajaTexto.pack(pady=5)

        idiomaLabel = ttk.Label(ventana, text="Idioma:", style="TLabel")
        idiomaLabel.pack(pady=5)
        idiomaCajaTexto = ttk.Entry(ventana, style="TEntry")
        idiomaCajaTexto.pack(pady=5)

        precioLabel = ttk.Label(ventana, text="Precio:", style="TLabel")
        precioLabel.pack(pady=5)
        precioCajaTexto = ttk.Entry(ventana, style="TEntry")
        precioCajaTexto.pack(pady=5)

        def cargarModificacion():
            # Mostrar valores actuales y permitir modificar solo si el usuario ingresa algo nuevo
            nombre = nombreCajaTexto.get().strip().upper() or proveedor[1]
            direccion = direccionCajaTexto.get().strip().upper() or proveedor[2]
            telefono = telefonoCajaTexto.get().strip().upper() or proveedor[3]
            email = emailCajaTexto.get().strip().upper() or proveedor[4]
            razonSocial = razonSocialCajaTexto.get().strip().upper() or proveedor[5]
            pais = paisCajaTexto.get().strip().upper() or proveedor[6]
            idioma = idiomaCajaTexto.get().strip().upper() or proveedor[7]
            precio = precioCajaTexto.get().strip() or proveedor[8]

            # Actualizar los datos en la base de datos
            cursor.execute("""
                UPDATE proveedores
                SET nombre = ?, direccion = ?, telefono = ?, email = ?, razonSocial = ?, pais = ?, idioma = ?, precio = ?
                WHERE codigo = ?
            """, (nombre, direccion, telefono, email, razonSocial, pais, idioma, precio, id))

            conn.commit()

            messagebox.showinfo("Éxito", "Proveedor modificado")
            # Cargo de nuevo modificarProveedor para volver atrás
            modificarProveedor()

        botonEnviar = ttk.Button(ventana, text="Modificar", command=cargarModificacion)
        botonEnviar.pack(pady=10)

        def volverAtras():
            modificarProveedor()

        botonVolver = ttk.Button(ventana, text="Volver", command=volverAtras)
        botonVolver.pack(pady=10)

    botonEnviar = ttk.Button(ventana, text="Modificar", command=pedirDatosAModificar)
    botonEnviar.pack(pady=10)

    def volverAtras():
        ventanaPrincipal()

    botonVolver = ttk.Button(ventana, text="Volver", command=volverAtras)
    botonVolver.pack(pady=10)

# <--------------------------------- MAIN --------------------------------->

# Mostrar la ventana principal
ventanaPrincipal()

# Iniciar la aplicación
ventana.mainloop()

# Cerrar la conexión a la base de datos
conn.close()
