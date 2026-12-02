import usuarios.conexion as conexion

connect = conexion.conectar()
database = connect[0]
cursor = connect[1]

# Listar los registros calificados de la base de datos, solo los detalles.
class Menu:

    def listar(self):
        sql = """
            SELECT
                t.nombreTecnologo,
                rc.fechaInicioRC,
                rc.fechaFinRC,
                rc.fechaActAutU,
                rc.fechaActuAutD
            FROM registro_calificado AS rc
            INNER JOIN oferta AS o
                ON rc.idOferta_FK = o.idOferta
            INNER JOIN tecnologos AS t
                ON o.codigoTec_FK = t.codigo
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        return resultado
    
    
       