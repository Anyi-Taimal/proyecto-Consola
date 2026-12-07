from menus import modelo
import menus.acciones as acciones

class Menu:

    def inicio(self, usuario):

        while True:

            if usuario[10] == 10:
                print("""
                ==============================
                    MENÚ PRINCIPAL
                ==============================

                1. Registro calificado
                2. Autoevaluaciones
                3. Renovación registro calificado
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

            else:
                print("""
                ==============================
                    MENÚ PRINCIPAL
                ==============================

                1. Ver autoevaluaciones asignadas
                2. Calificar autoevaluaciones
                3. Salir
                """)

                opcion = input("Selecciona una opción: ")

                if opcion == "1":
                    consulta = acciones.Acciones()
                    consulta.mostrarAutoevaluacionesAsignadas(usuario)

                elif opcion == "2":
                    calificar = acciones.Acciones()
                    calificar.calificarAutoevaluacion(usuario)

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

            1. Estado
            2. Crear autoevaluación
            3. Evidencias
            4. Calificar autoevaluación
            5. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                self.registroAutoevaluaciones(usuario)

            elif opcion == "2":
                crear = acciones.Acciones()
                crear.crearAutoevaluacion(usuario)

            elif opcion == "3":
                evidencias = acciones.Acciones()
                evidencias.menuEvidencias(usuario)

            elif opcion == "4":
                calificar = acciones.Acciones()
                calificar.calificarAutoevaluacion(usuario)

            elif opcion == "5":
                print("Regresando al menú principal...")
                break

            else:
                print("Opción no válida")
                
    def registroAutoevaluaciones(self, usuario):

        while True:
            print("""
            ==============================
                    ESTADO
            ==============================

            1. Pendientes por asignar roles
            2. Listas para cargar evidencias
            3. En proceso de calificación
            4. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                pendientes = acciones.Acciones()
                pendientes.mostrarPendientes(usuario)

            elif opcion == "2":
                evidencias = acciones.Acciones()
                evidencias.mostrarTerminadas(usuario)

            elif opcion == "3":
                calificacion = acciones.Acciones()
                calificacion.mostrarEnCalificacion(usuario)

            elif opcion == "4":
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
                
                
    def renovacionRegistroCalificado(self, usuario):

        while True:
            print("""
            =====================================
            RENOVACIÓN REGISTRO CALIFICADO
            =====================================

            1. Seleccionar tecnólogo
            2. Atrás
            """)

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                print("\nFuncionalidad de selección de tecnólogos.")
                print("Próximamente podrás subir evidencias por condición.")

            elif opcion == "2":
                print("\nRegresando al menú principal...")
                break

            else:
                print("\nOpción no válida.")
                
    