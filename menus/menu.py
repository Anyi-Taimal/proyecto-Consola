import menus.acciones as acciones

class Menu:

    def inicio(self, usuario):

        while True:
            print("""
            ==============================
                  MENÚ PRINCIPAL
            ==============================

            1. Registro calificado
            2. Autoevaluaciones
            3. Salir
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.registroCalificado(usuario)

            elif opcion == "2":
                self.autoevaluaciones(usuario)

            elif opcion == "3":
                print("¡Hasta pronto!")
                break

            else:
                print("Opción no válida, intenta nuevamente")
                
    def autoevaluaciones(self, usuario):

        while True:
            print("""
            ==============================
                AUTOEVALUACIONES
            ==============================

            1. Registro
            2. Completadas
            3. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.registroAutoevaluaciones(usuario)

            elif opcion == "2":
                print("La opción de completadas la desarrollaremos después.")

            elif opcion == "3":
                print("Regresando al menú principal...")
                break

            else:
                print("Opción no válida")
                
    def registroAutoevaluaciones(self, usuario):

        while True:
            print("""
            ==============================
                REGISTRO
            ==============================

            1. Pendientes
            2. Terminadas
            3. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                pendientes = acciones.Acciones()
                pendientes.mostrarPendientes(usuario)

            elif opcion == "2":
                print("Aquí mostraremos las autoevaluaciones terminadas.")

            elif opcion == "3":
                print("Regresando a Autoevaluaciones...")
                break

            else:
                print("Opción no válida")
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
                creacion = acciones.Acciones()
                creacion.crearAutoevaluacion(usuario)

            elif opcion == "3":
                print("Regresando al menú principal...")
                break

            else:
                print("Opción no válida")