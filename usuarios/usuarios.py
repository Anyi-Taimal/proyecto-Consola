import datetime
import mysql.connector
import usuarios.conexion as conexion
from usuarios.conexion import clave

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

class Usuario:
    def __init__(self, nombre='', apellidos='', tipo_Documento='', numero_documento='', email='', password='', regionales=None, roles=None, centros=None, areas=None):
        
        self.nombre = nombre
        self.apellidos = apellidos
        self.tipo_documento = tipo_Documento
        self.numero_documento = numero_documento
        self.email = email
        self.password = password
        self.regionales = regionales
        self.roles = roles
        self.centros = centros
        self.areas = areas

    def registrar(self):

        fecha = datetime.datetime.now()

        # Cifrar contraseña
        cursor.execute(
            "SELECT EncriptarDato(%s, %s)",
            (self.password, clave)
        )

        cifrado = cursor.fetchone()[0]
        
        # Consulta SQL
        sql = """INSERT INTO usuarios (
            fechaRegistro,
            nombreUsuario,
            apellidoUsuario,
            tipoDocumento,
            documentoIdentificación,
            correoSena,
            claveUsuario,
            activo,
            idRegional_fk,
            idRoles_FK,
            idCentro_FK,
            idArea_FK
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

        usuario = (fecha, self.nombre, self.apellidos, self.tipo_documento, self.numero_documento, self.email, cifrado, 'Si', self.regionales, self.roles, self.centros, self.areas)

        try:
            cursor.execute(sql, usuario)
            database.commit()
            result = [cursor.rowcount, self]

        except mysql.connector.Error as error:
            print("Error al registrar:", error)
            database.rollback()
            result = [0, self]

        return result

    def identificar(self):

        connect = conexion.conectar()

        if connect is None:
            return None
        database, cursor = connect
        sql = """SELECT * FROM usuarios
                WHERE correoSena = %s
                AND claveUsuario = EncriptarDato(%s, %s)"""

        usuario = (self.email, self.password, conexion.clave)

        cursor.execute(sql, usuario)
        result = cursor.fetchone()

        return result
