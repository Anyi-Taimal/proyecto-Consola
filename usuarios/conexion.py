import mysql.connector

clave = "anyi200007taimal"

def conectar():
    try:
        database = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="arc",
            port=3306,
            charset="utf8mb4"
        )

        cursor = database.cursor(buffered=True)

        return [database, cursor]

    except mysql.connector.Error as error:
        print(f"Error de conexión: {error}")
        return None