import menus.acciones as acciones

class Menu:

    def inicio(self, usuario):

        while True:
            print("""
            ==============================
                  MENÚ PRINCIPAL
            ==============================

            1. Registro calificado
            2. Salir
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.registroCalificado(usuario)

            elif opcion == "2":
                print("¡Hasta pronto!")
                break

            else:
                print("Opción no válida, intenta nuevamente")
    def registroCalificado(self, usuario):

        while True:
            print("""
            ==============================
            REGISTRO CALIFICADO
            ==============================

            1. Consultar registros
            2. Realizar autoevaluación
            3. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                consulta = acciones.Acciones()
                consulta.mostrar(usuario)

            elif opcion == "2":
                print("Has seleccionado Realizar autoevaluación")

            elif opcion == "3":
                print("Regresando al menú principal...")
                break

            else:
                print("Opción no válida")