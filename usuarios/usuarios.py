import datetime
import hashlib
import usuarios.conexion as conexion
from conexion import clave

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Usuario:
    def __init__(self, nombre, apellidos, tipo_Documento, numero_documento, email, password, roles, centros, areas):
            self.nombre = nombre
            self.apellidos = apellidos
            self.tipo_documento = tipo_Documento
            self.numero_documento = numero_documento
            self.email = email
            self.password = password
            self.roles = roles
            self.centros = centros
            self.areas = areas
            
    def registrar (self):
        fecha = datetime.datetime.now()
        
        # Cifrar contraseña
        cursor.execute(
            "SELECT EncriptarDato(%s, %s)",
            (self.password, clave)
        )

        cifrado = cursor.fetchone()[0]
        
        
        sql = "INSERT INTO usuario VALUES(null, %s, %s, %s, %s, %s)"
        usuario = (fecha, self.nombre, self.apellidos, self.self.tipo_documento, self.numero_documento, self.email, cifrado, self.self.roles, self.self.centros, self.self.areas)
        
        
        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]
            
        except:
            result = [0, self]
        
        return result
        
    def identificar(self):
        sql = "SELECT * FROM usuario WHERE email = %s AND password = %s"
        
        #Cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))
        
        #Dtaos para la consulta
        usuario = (self.email, cifrado.hexdigest())
        
        cursor.execute(sql, usuario)
        result = cursor.fetchone()
        
        return result
        