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
            3. Renovacion registro calificado
            4. Salir
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.registroCalificado(usuario)

            elif opcion == "2":
                self.autoevaluaciones(usuario)
            
            elif opcion == "3":
                self.renovacionRegistroCalificado(usuario)

            elif opcion == "4":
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

            1. En registro
            2. Terminadas
            3. Crear autoevaluación
            4. Evidencias
            5. Calificar autoevaluación
            6. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.registroAutoevaluaciones(usuario)

            elif opcion == "2":
                terminadas = acciones.Acciones()
                terminadas.mostrarTerminadas(usuario)

            elif opcion == "3":
                self.crearAutoevaluacion(usuario)

            elif opcion == "4":
                evidencias = acciones.Acciones()
                evidencias.menuEvidencias(usuario)

            elif opcion == "5":
                print("Calificar autoevaluación...")
                break
            elif opcion == "6":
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
                terminadas = acciones.Acciones()
                terminadas.mostrarTerminadas(usuario)

            elif opcion == "3":
                print("Regresando a Autoevaluaciones...")
                break

            else:
                print("Opción no válida")
                
        #Menu de la opcion de registro calificado
        
    def registroCalificado(self, usuario):

        while True:
            print("""
            ==============================
            REGISTRO CALIFICADO
            ==============================

            1. Ver registros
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
                
    #Menu de la opcion de evidencias
            
    def menuEvidencias(self, usuario):

        while True:
            print("""
            ==============================
                    EVIDENCIAS
            ==============================

            1. Subir evidencias
            2. Ver evidencias
            3. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.subirEvidencias(usuario)

            elif opcion == "2":
                self.probarEvidencias(usuario)

            elif opcion == "3":
                break

            else:
                print("Opción no válida.")