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
        Proveedor.cont+=1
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
    @codigo.setter
    def codigo(self, codigo):
        self.__codigo = codigo

    @property
    def nombre(self):
        return self.__nombre
    @nombre.setter
    def nombre(self, nombre):
        self.__nombre=nombre

    @property
    def direccion(self):
        return self.__direccion
    @direccion.setter
    def direccion(self, direccion):
        self.__direccion=direccion

    @property
    def telefono(self):
        return self.__telefono
    
    @telefono.setter
    def telefono(self, telefono):
        self.__telefono=telefono

    @property
    def email(self):
        return self.__email
    @email.setter
    def email(self, email):
        self.__email=email

    @property
    def idioma(self):
        return self.__idioma
    @idioma.setter
    def nombre(self, idioma):
        self.__idioma=idioma
        
    @property
    def precio(self):
        return self.__precio
    @precio.setter
    def precio(self, precio):
        self.__precio=precio

    @property
    def razonSocial(self):
        return self.__razonSocial
    @razonSocial.setter
    def razonSocial(self, razonSocial):
        self.__razonSocial=razonSocial

    @property
    def pais(self):
        return self.__pais
    @pais.setter
    def pais(self, pais):
        self.__pais=pais

   