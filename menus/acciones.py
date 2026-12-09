from dbm import error

import menus.modelo as modelo
from datetime import datetime
import mysql.connector
import usuarios.conexion as conexion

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
            print(f"Fecha de apertura RC: {registro[1]}")
            print(f"Fecha de finalización RC: {registro[2]}")
            print(f"Primera autoevaluación: {registro[3]}")
            print(f"Segunda actualización: {registro[4]}")
            print(f"Fecha de renovación RC: {registro[5]}")
            print("------------------------------------")
            
    def mostrarPendientes(self, usuario):

        registro = modelo.Menu()
        pendientes = registro.listarAutoevaluacionesPendientes()

        print("\n========== AUTOEVALUACIONES PENDIENTES ==========")

        if not pendientes:
            print("\nNo hay autoevaluaciones pendientes.")
            return

        for indice, pendiente in enumerate(pendientes, start=1):
            print(f"\n{indice}. Tecnólogo: {pendiente[2]}")
            print(f"   Tipo: {pendiente[3]} autoevaluación")

        opcion = input("\nSelecciona una autoevaluación: ")

        if not opcion.isdigit():
            print("Debes ingresar un número.")
            return

        indice = int(opcion) - 1

        if not 0 <= indice < len(pendientes):
            print("Opción no válida.")
            return

        seleccionada = pendientes[indice]

        print("\nAutoevaluación seleccionada:")
        print(f"Tecnólogo: {seleccionada[2]}")
        print(f"Tipo: {seleccionada[3]}")
        self.crearAutoevaluacion(usuario, seleccionada)

    def crearAutoevaluacion(self, usuario, pendiente=None):
        
        registro = modelo.Menu()

        if pendiente is not None:

            id_autoevaluacion = pendiente[0]
            oferta_seleccionada = pendiente[1]
            numero_autoevaluacion = pendiente[3]

            print("\n========== CONTINUAR AUTOEVALUACIÓN ==========")
            print(f"Tecnólogo: {pendiente[2]}")
            print(f"Tipo: {numero_autoevaluacion}")

        else:

            print("\n========== CREAR AUTOEVALUACIÓN ==========")

            tecnologos = registro.listarTecnologos()

            if not tecnologos:
                print("No hay tecnólogos disponibles.")
                return
            print("\nSelecciona el tecnólogo:\n")

            for indice, tecnologo in enumerate(tecnologos, start=1):

                print(f"{indice}. {tecnologo[1]}")
                print(f"   ID Registro calificado: {tecnologo[4]}")
                print(f"   Fecha de inicio: {tecnologo[5]}")
                print(f"   Fecha de finalización: {tecnologo[6]}")
                print(f"   Primera autoevaluación: {tecnologo[7]}")
                print(f"   Segunda actualización: {tecnologo[8]}")
                print("-" * 55)

            opcion = input("\nSelecciona una opción: ")

            if not opcion.isdigit():
                print("Debes ingresar un número.")
                return

            indice = int(opcion) - 1

            if not 0 <= indice < len(tecnologos):
                print("Opción no válida.")
                return

            oferta_seleccionada = tecnologos[indice][0]

            estado_primera = tecnologos[indice][2]
            estado_segunda = tecnologos[indice][3]

            print("\nSelecciona la autoevaluación:")
            print(f"1. Primera ({estado_primera})")
            print(f"2. Segunda ({estado_segunda})")

            opcion = input("Selecciona una opción: ")

            if opcion == "1":
                numero_autoevaluacion = "Primera"
                estado_oferta = estado_primera

            elif opcion == "2":
                numero_autoevaluacion = "Segunda"
                estado_oferta = estado_segunda

            else:
                print("Opción no válida.")
                return

            if estado_oferta == "Realizada":
                print("\nEsta autoevaluación ya fue completada.")
                return

            autoevaluacion = registro.buscarAutoevaluacion(
                oferta_seleccionada,
                numero_autoevaluacion
            )

            if autoevaluacion is None:

                id_autoevaluacion = registro.registrarAutoevaluacion(
                    oferta_seleccionada,
                    numero_autoevaluacion
                )

                print("\nSe ha iniciado una nueva autoevaluación.")

            elif autoevaluacion[1] == "Pendiente":

                id_autoevaluacion = autoevaluacion[0]

                print("\nSe encontró una autoevaluación pendiente.")
                print("Continuaremos con las asignaciones faltantes.")

            else:
                print("\nEsta autoevaluación ya está terminada.")
                return

                # Recuperar o registrar fechas de la autoevaluación
        try:
            fechas = registro.obtenerFechasAutoevaluacion(
                    id_autoevaluacion
                )

            if fechas:

                fecha_inicio = fechas[0]
                fecha_fin = fechas[1]

                print("\nSe recuperaron las fechas originales.")
                print(f"Fecha de inicio: {fecha_inicio}")
                print(f"Fecha de finalización: {fecha_fin}")

            else:

                fecha_inicio = input(
                    "\nIngresa la fecha de inicio para evaluar (AAAA-MM-DD): "
                )

                fecha_inicio = datetime.strptime(
                    fecha_inicio, "%Y-%m-%d"
                ).date()

                fecha_fin = input(
                    "Ingresa la fecha de finalización para evaluar (AAAA-MM-DD): "
                )

                fecha_fin = datetime.strptime(
                    fecha_fin, "%Y-%m-%d"
                ).date()

            if fecha_fin < fecha_inicio:
                print("\nLa fecha final no puede ser anterior a la fecha inicial.")
                return

            print("\nFechas registradas correctamente.")

            progreso = registro.progresoAutoevaluacion(
                id_autoevaluacion
            )

            total_items = progreso[0]
            items_asignados = progreso[1]

            print(
                f"\nProgreso: {items_asignados} de "
                f"{total_items} ítems asignados."
            )

            # Ciclo principal de asignaciones
            while items_asignados < total_items:

                print("\n========== NUEVA ASIGNACIÓN ==========")

                # Seleccionar la condición
                condiciones = registro.listarCondiciones()

                if not condiciones:
                    print("\nNo hay condiciones disponibles.")
                    return

                print("\nSelecciona una condición:")

                for indice, condicion in enumerate(condiciones, start=1):
                    print(f"{indice}. {condicion[1]}")

                opcion = input("\nSelecciona una opción: ")

                if not opcion.isdigit():
                    print("Debes ingresar un número.")
                    continue

                indice = int(opcion) - 1

                if 0 <= indice < len(condiciones):
                    condicion_seleccionada = condiciones[indice][0]
                    print("\n==============================")
                else:
                    print("Opción de condición no válida.")
                    continue

                # Seleccionar un ítem de la condición elegida
                items = registro.listarItems(
                    condicion_seleccionada,
                    id_autoevaluacion
                )

                if not items:
                    print("\nEsta condición no tiene ítems disponibles.")
                    continue

                print("\nSelecciona un ítem:")

                for indice, item in enumerate(items, start=1):
                    print(f"{indice}. {item[1]}")

                opcion = input("\nSelecciona una opción: ")

                if not opcion.isdigit():
                    print("Debes ingresar un número.")
                    continue

                indice = int(opcion) - 1

                if 0 <= indice < len(items):
                    item_seleccionado = items[indice][0]
                else:
                    print("Opción de ítem no válida.")
                    continue

                # Seleccionar los cuatro roles evaluadores
                roles = registro.listarRoles()

                if len(roles) < 4:
                    print("\nNo hay suficientes roles disponibles.")
                    return

                roles_seleccionados = []

                while len(roles_seleccionados) < 4:

                    print("\nRoles disponibles:")

                    for indice, rol in enumerate(roles, start=1):
                        print(f"{indice}. {rol[1]}")

                    print(
                        f"\nSelecciona el rol "
                        f"{len(roles_seleccionados) + 1} de 4:"
                    )

                    opcion = input("Selecciona una opción: ")

                    if not opcion.isdigit():
                        print("Debes ingresar un número.")
                        continue

                    indice = int(opcion) - 1

                    if 0 <= indice < len(roles):

                        rol_seleccionado = roles[indice][0]

                        if rol_seleccionado in roles_seleccionados:
                            print(
                                "Este rol ya fue seleccionado. "
                                "Escoge otro."
                            )
                            continue

                        roles_seleccionados.append(rol_seleccionado)
                        print("Rol seleccionado correctamente.")

                    else:
                        print("Opción de rol no válida.")
                        
                    # Seleccionar el responsable de las evidencias
                print("\nSelecciona el rol encargado de conseguir las evidencias:")

                for indice, rol_id in enumerate(roles_seleccionados, start=1):

                    nombre_rol = next(
                        rol[1] for rol in roles if rol[0] == rol_id
                    )

                    print(f"{indice}. {nombre_rol}")

                opcion = input("\nSelecciona una opción: ")

                if not opcion.isdigit() or not 1 <= int(opcion) <= 4:
                    print("Opción no válida.")
                    continue

                rol_evidencia = roles_seleccionados[int(opcion) - 1]

                # Guardar la asignación cuando estén los cuatro roles
                try:
                    asignacion = registro.guardarAsignacion(
                        id_autoevaluacion,
                        oferta_seleccionada,
                        fecha_inicio,
                        fecha_fin,
                        item_seleccionado,
                        roles_seleccionados,
                        rol_evidencia
                    )

                    print("\n¡Asignación guardada correctamente!")
                    print(f"Número de asignación: {asignacion}")

                    items_asignados += 1

                    print("\n¿Qué deseas hacer?")
                    print("1. Continuar con el siguiente ítem")
                    print("2. Dejar autoevaluación pendiente")

                    opcion = input("Selecciona una opción: ")

                    if opcion == "2":
                        print("\nLa autoevaluación quedó pendiente.")
                        return

                    elif opcion != "1":
                        print(
                            "\nOpción no válida. "
                            "Continuaremos con el siguiente ítem."
                        )

                except Exception as error:
                    print("\nNo se pudo guardar la asignación.")
                    print(f"Error: {error}")
                    return

            # Finalizar cuando todos los ítems estén asignados
            registro.finalizarAutoevaluacion(
                id_autoevaluacion,
                oferta_seleccionada,
                numero_autoevaluacion
            )

            print("\n¡Autoevaluación completada correctamente!")

        except ValueError:
            print(
                "\nFormato de fecha incorrecto. "
                "Utiliza AAAA-MM-DD."
            )
            return
        
    def mostrarTerminadas(self, usuario):

        registro = modelo.Menu()
        terminadas = registro.listarAutoevaluacionesTerminadas()

        print("\n========== AUTOEVALUACIONES TERMINADAS ==========")

        if not terminadas:
            print("\nNo hay autoevaluaciones terminadas.")
            return

        for indice, autoevaluacion in enumerate(terminadas, start=1):
            print(f"\n{indice}. Tecnólogo: {autoevaluacion[2]}")
            print(f"   Tipo: {autoevaluacion[3]} autoevaluación")
            
    
    
    def mostrarEnCalificacion(self, usuario):

        registro = modelo.Menu()
        en_calificacion = registro.listarAutoevaluacionesEnCalificacion()

        print("\n========== AUTOEVALUACIONES EN CALIFICACIÓN ==========")

        if not en_calificacion:
            print("\nNo hay autoevaluaciones en proceso de calificación.")
            return

        for indice, autoevaluacion in enumerate(en_calificacion, start=1):
            print(f"\n{indice}. Tecnólogo: {autoevaluacion[2]}")
            print(f"   Tipo: {autoevaluacion[3]} autoevaluación")

        try:
            seleccion = int(input("\nSelecciona una autoevaluación (0 para volver): "))

            if seleccion == 0:
                return

            if seleccion < 1 or seleccion > len(en_calificacion):
                print("\nSelección no válida.")
                return

            autoevaluacion_seleccionada = en_calificacion[seleccion - 1]
            id_autoevaluacion = autoevaluacion_seleccionada[0]

            resultado = registro.listarValoracionesPorCondicion(id_autoevaluacion)

            condiciones = {}

            for item in resultado:
                id_condicion = item[3]
                nombre_condicion = item[4]
                calificacion = item[9]

                if id_condicion not in condiciones:
                    condiciones[id_condicion] = {
                        "nombre": nombre_condicion,
                        "calificaciones": []
                    }

                if calificacion is not None:
                    condiciones[id_condicion]["calificaciones"].append(
                        float(calificacion)
                    )

            print("\n========== AVANCE POR CONDICIÓN ==========")

            lista_condiciones = list(condiciones.items())

            for indice, (id_condicion, condicion) in enumerate(lista_condiciones, start=1):

                calificaciones = condicion["calificaciones"]

                if calificaciones:
                    promedio = sum(calificaciones) / len(calificaciones)
                    texto_promedio = f"{promedio:.2f}"
                else:
                    texto_promedio = "Sin calificaciones"

                print(f"\n{indice}. {condicion['nombre']}")
                print(f"   Promedio: {texto_promedio}")

            try:
                seleccion_condicion = int(
                    input("\nSelecciona una condición (0 para volver): ")
                )

                if seleccion_condicion == 0:
                    return

                if seleccion_condicion < 1 or seleccion_condicion > len(lista_condiciones):
                    print("\nSelección no válida.")
                    return

                id_condicion_seleccionada = lista_condiciones[seleccion_condicion - 1][0]

                print("\n========== DETALLE DE LA CONDICIÓN ==========")

                for item in resultado:
                    if item[3] == id_condicion_seleccionada:
                        print(f"\nÍtem {item[1]}: {item[2]}")
                        print(f"Rol 1: {item[5] if item[5] is not None else 'Pendiente'}")
                        print(f"Rol 2: {item[6] if item[6] is not None else 'Pendiente'}")
                        print(f"Rol 3: {item[7] if item[7] is not None else 'Pendiente'}")
                        print(f"Rol 4: {item[8] if item[8] is not None else 'Pendiente'}")
                        print(
                            "Consolidado:",
                            item[9] if item[9] is not None else "Pendiente"
                        )
            except ValueError:
                print("\nDebes ingresar un número válido.")
                
        except ValueError:
            print("\nDebes ingresar un número válido.")
            
            #Subir evidencias    
    
    def subirEvidencias(self, usuario):

        registro = modelo.Menu()

        print("\n========== SUBIR EVIDENCIAS ==========")

        autoevaluaciones = registro.listarAutoevaluacionesParaSubirEvidencias()

        if not autoevaluaciones:
            print("\nNo hay autoevaluaciones disponibles.")
            return

        print("\nSelecciona una autoevaluación:\n")

        for indice, autoevaluacion in enumerate(autoevaluaciones, start=1):
            print(f"{indice}. Tecnólogo: {autoevaluacion[2]}")
            print(f"   Tipo: {autoevaluacion[3]} autoevaluación")

        opcion = input("\nSelecciona una opción: ")

        if not opcion.isdigit():
            print("Debes ingresar un número.")
            return

        indice = int(opcion) - 1

        if not 0 <= indice < len(autoevaluaciones):
            print("Opción no válida.")
            return

        seleccionada = autoevaluaciones[indice]

        id_autoevaluacion = seleccionada[0]
        id_usuario = usuario[0]

        print("\nAutoevaluación seleccionada:")
        print(f"Tecnólogo: {seleccionada[2]}")
        print(f"Tipo: {seleccionada[3]}")

        # Ciclo para seguir subiendo evidencias
        while True:
            
            print("\n¿Qué deseas hacer?")
            print("1. Subir evidencias")
            print("2. Finalizar carga de evidencias")
            print("3. Dejar pendiente la carga")

            opcion = input("\nSelecciona una opción: ")

            if opcion == "2":
                try:
                    registro.finalizarCargaEvidencias(
                        id_autoevaluacion
                    )

                    print("\n¡Carga de evidencias finalizada!")
                    print("Los roles ya pueden comenzar a calificar.")
                    return

                except Exception as error:
                    print(f"\nNo se pudo finalizar la carga: {error}")
                    continue

            elif opcion == "3":
                print("\nLa carga de evidencias quedó pendiente.")
                return

            elif opcion != "1":
                print("Opción no válida.")
                continue

            # Seleccionar una condición
            condiciones = registro.listarCondiciones()

            if not condiciones:
                print("\nNo hay condiciones disponibles.")
                return

            print("\nSelecciona una condición:\n")

            for indice, condicion in enumerate(condiciones, start=1):
                print(f"{indice}. {condicion[1]}")

            opcion = input("\nSelecciona una opción: ")

            if not opcion.isdigit():
                print("Debes ingresar un número.")
                continue

            indice = int(opcion) - 1

            if not 0 <= indice < len(condiciones):
                print("Opción no válida.")
                continue

            id_condicion = condiciones[indice][0]

            print(f"\nCondición seleccionada: {condiciones[indice][1]}")

            # Consultar los ítems asignados a la condición
            items = registro.listarItemsAsignados(
                id_condicion,
                id_autoevaluacion
            )

            if not items:
                print("\nEsta condición no tiene ítems asignados.")
                continue

            print("\nSelecciona el ítem al que deseas subir evidencias:\n")

            for indice, item in enumerate(items, start=1):
                print(f"{indice}. {item[2]}")

            opcion = input("\nSelecciona un ítem: ")

            if not opcion.isdigit():
                print("Debes ingresar un número.")
                continue

            indice = int(opcion) - 1

            if not 0 <= indice < len(items):
                print("Opción no válida.")
                continue

            item_seleccionado = items[indice]

            id_asignacion = item_seleccionado[0]

            print("\nÍtem seleccionado:")
            print(item_seleccionado[2])

            documentos = []

            while len(documentos) < 5:

                nombre_documento = input(
                    f"\nEscribe el nombre del documento {len(documentos) + 1}: "
                )

                if not nombre_documento.strip():
                    print("Debes ingresar un nombre.")
                    continue

                documentos.append(nombre_documento)

                if len(documentos) == 5:
                    break

                continuar = input(
                    "¿Deseas agregar otro documento? (s/n): "
                ).lower()

                if continuar != "s":
                    break

            # Guardar las evidencias
            try:
                evidencia = registro.guardarEvidencias(
                    id_asignacion,
                    id_usuario,
                    documentos
                )

                print("\n¡Evidencias guardadas correctamente!")
                print(f"Número de registro: {evidencia}")

                continue

            except Exception as error:
                print("\nNo se pudieron guardar las evidencias.")
                print(f"Error: {error}")
                return
            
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
    
    
            
    def probarEvidencias(self, usuario):

        registro = modelo.Menu()

        autoevaluaciones = registro.listarAutoevaluacionesTerminadas()

        if not autoevaluaciones:
            print("No hay autoevaluaciones disponibles.")
            return

        for indice, autoevaluacion in enumerate(autoevaluaciones, start=1):
            print(f"{indice}. {autoevaluacion[2]} - {autoevaluacion[3]}")

        opcion = input("Selecciona una autoevaluación: ")

        if not opcion.isdigit() or not 1 <= int(opcion) <= len(autoevaluaciones):
            print("Opción no válida.")
            return

        seleccionada = autoevaluaciones[int(opcion) - 1]

        evidencias = registro.listarEvidencias(seleccionada[0])

        print("\n========== EVIDENCIAS ==========")
        print(f"Tecnólogo: {seleccionada[2]}")
        print(f"Autoevaluación: {seleccionada[3]}")

        condicion_actual = None

        for evidencia in evidencias:

            condicion = evidencia[0]
            id_item = evidencia[1]
            documentos = evidencia[3:8]

            if condicion != condicion_actual:
                condicion_actual = condicion
                print(f"\n========== {condicion.upper()} ==========")

            print(f"\nÍtem {id_item}")

            archivos = [archivo for archivo in documentos if archivo]

            if archivos:
                for archivo in archivos:
                    print(f"  - {archivo}")
            else:
                print("  - Sin evidencias")
            
    def calificarAutoevaluacion(self, usuario):

        registro = modelo.Menu()

        id_rol = usuario[10]

        autoevaluaciones = registro.listarAutoevaluacionesParaCalificar(id_rol)

        if not autoevaluaciones:
            print("No hay autoevaluaciones disponibles.")
            return

        print("\n========== AUTOEVALUACIONES DISPONIBLES ==========")

        for indice, autoevaluacion in enumerate(autoevaluaciones, start=1):
            print(f"{indice}. {autoevaluacion[2]} - {autoevaluacion[3]}")

        opcion = input("\nSelecciona una autoevaluación: ")

        if not opcion.isdigit() or not 1 <= int(opcion) <= len(autoevaluaciones):
            print("Opción no válida.")
            return

        seleccionada = autoevaluaciones[int(opcion) - 1]

        id_autoevaluacion = seleccionada[0]
        id_rol = usuario[10]

        items = registro.listarItemsParaCalificar(
            id_autoevaluacion,
            id_rol
        )

        if not items:
            print("No hay items asignadas a tu rol en esta autoevaluación.")
            return

        print("\n========== EVIDENCIAS PARA CALIFICAR ==========")

        for indice, item in enumerate(items, start=1):

            condicion = item[1]
            id_item = item[2]
            descripcion = item[3]
            documentos = item[4:9]

            print(f"\n{indice}. {condicion.upper()}")
            print(f"Ítem {id_item}: {descripcion}")

            archivos = [archivo for archivo in documentos if archivo]

            if archivos:
                for archivo in archivos:
                    print(f"  - {archivo}")
            else:
                print("  - Sin documentos")

        opcion = input("\nSelecciona el ítem que deseas calificar: ")

        if not opcion.isdigit() or not 1 <= int(opcion) <= len(items):
            print("Opción no válida.")
            return

        item_seleccionado = items[int(opcion) - 1]

        id_asignacion = item_seleccionado[0]

        while True:
            try:
                calificacion = float(input("Ingresa la calificación (0.0 a 5.0): "))

                if 0 <= calificacion <= 5 and round(calificacion, 1) == calificacion:
                    break

                print("La calificación debe estar entre 0.0 y 5.0, con un decimal como máximo.")

            except ValueError:
                print("Ingresa un número válido.")

        observaciones = input("Observaciones (opcional): ").strip()

        registro.guardarValoracionIndividual(
            id_asignacion,
            usuario[0],
            calificacion,
            observaciones if observaciones else None
        )

        print("Calificación guardada correctamente.")
        
    def mostrarAutoevaluacionesAsignadas(self, usuario):

        registro = modelo.Menu()
        id_rol = usuario[10]

        autoevaluaciones = registro.listarAutoevaluacionesParaCalificar(id_rol)

        print("\n========== AUTOEVALUACIONES ASIGNADAS ==========")

        if not autoevaluaciones:
            print("\nNo tienes autoevaluaciones asignadas.")
            return

        for indice, autoevaluacion in enumerate(autoevaluaciones, start=1):
            print(f"\n{indice}. Tecnólogo: {autoevaluacion[2]}")
            print(f"   Tipo: {autoevaluacion[3]} autoevaluación")