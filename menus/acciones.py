import menus.modelo as modelo


class Acciones:

    def mostrar(self, usuario):

        print("\n========== REGISTROS CALIFICADOS ==========")

        registro = modelo.Menu()
        registros = registro.listar()

        if not registros:
            print("\nNo hay registros calificados disponibles.")
            return

        for registro in registros:  
            print("\n------------------------------------")
            print(f"Nombre del tecnólogo: {registro[0]}")
            print(f"Fecha de apertura: {registro[1]}")
            print(f"Fecha de finalización: {registro[2]}")
            print(f"Primera autoevaluación: {registro[3]}")
            print(f"Segunda actualización: {registro[4]}")
            print("------------------------------------")