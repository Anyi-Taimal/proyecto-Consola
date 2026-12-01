import mysql.connector

clave = 'anyi200007taimal'

def conectar():
    try:
        database = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="arcc",
            port=3306,
            charset="utf8mb4"
        )

        cursor = database.cursor(buffered=True)

        return [database, cursor]

    except mysql.connector.Error as error:
        print("Error de conexión:", error)
        return None