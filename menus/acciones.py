
import menus.modelo as modelo
from datetime import datetime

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

        print("\n========== CREAR AUTOEVALUACIÓN ==========")
        
        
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

            print("\nSelecciona el tecnólogo:")

            for indice, tecnologo in enumerate(tecnologos, start=1):
                print(f"{indice}. {tecnologo[1]}")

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
            if pendiente is not None:

                fechas = registro.obtenerFechasAutoevaluacion(
                    id_autoevaluacion
                )

            else:
                fechas = None

            if fechas:

                fecha_inicio = fechas[0]
                fecha_fin = fechas[1]

                print("\nSe recuperaron las fechas originales.")
                print(f"Fecha de inicio: {fecha_inicio}")
                print(f"Fecha de finalización: {fecha_fin}")

            else:

                fecha_inicio = input(
                    "\nIngresa la fecha de inicio (AAAA-MM-DD): "
                )

                fecha_inicio = datetime.strptime(
                    fecha_inicio, "%Y-%m-%d"
                ).date()

                fecha_fin = input(
                    "Ingresa la fecha de finalización (AAAA-MM-DD): "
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

                # Seleccionar el expositor
                expositores = registro.listarExpositores()

                if not expositores:
                    print("\nNo hay instructores activos disponibles.")
                    return

                print("\nSelecciona el expositor:")

                for indice, expositor in enumerate(expositores, start=1):

                    nombre = (
                        expositor[1].decode("utf-8")
                        if isinstance(expositor[1], bytes)
                        else expositor[1]
                    )

                    apellido = (
                        expositor[2].decode("utf-8")
                        if isinstance(expositor[2], bytes)
                        else expositor[2]
                    )

                    print(f"{indice}. {nombre} {apellido}")

                opcion = input("\nSelecciona una opción: ")

                if not opcion.isdigit():
                    print("Debes ingresar un número.")
                    continue

                indice = int(opcion) - 1

                if 0 <= indice < len(expositores):
                    expositor_seleccionado = expositores[indice][0]
                else:
                    print("Opción de expositor no válida.")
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

                # Guardar la asignación cuando estén los cuatro roles
                try:
                    asignacion = registro.guardarAsignacion(
                        id_autoevaluacion,
                        oferta_seleccionada,
                        expositor_seleccionado,
                        fecha_inicio,
                        fecha_fin,
                        item_seleccionado,
                        roles_seleccionados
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