import usuarios.usuarios as modelo
import usuarios.conexion as conexion
import menus.menu as menu
from rich.console import Console
from rich.panel import Panel

console = Console()


class Acciones:
    
    def registro(self):
        console.print("\n[cyan]================================[/cyan]")
        console.print("[bold]     SISTEMA DE AUTOEVALUACIÓN[/bold]")
        console.print("[cyan]================================[/cyan]")
        console.print("\n       REGISTRO DE USUARIO\n")
        
        connect = conexion.conectar()
        cursor = connect[1]
        
        nombre = input("Ingresa tus nombres: ")
        apellidos = input("Ingresa tus apellidos tus apellidos: ")
        
        print("\nSelecciona tu tipo de documento")
        print(" 1. Cedula de ciudadania")
        print(" 2. Targeta de identidad")
        
        tipo_documento = input("Selecciona una opción: ")

        if tipo_documento == "1":
            tipo_documento = "CC"
        elif tipo_documento == "2":
            tipo_documento = "TI"
        else:
            print("Opción no válida")
            return
        
        numero_documento = input("Ingresa tu número de documento: ")
        email = input("Ingresa tu correo Sena: ")
        password = input("digita una contraseña: ")
        
        # Seleccionar regional de la base de datos
        
        cursor.execute("""
            SELECT idRegional, nombreRegional
            FROM regionales
            WHERE nombreRegional = %s
            ORDER BY nombreRegional
            """, ("Cauca",))

        regionales = cursor.fetchall()

        print("\nSelecciona tu regional:")

        for indice, regional in enumerate(regionales, start=1):
            print(f"{indice}. {regional[1]}")

        opcion_regional = input("Selecciona una opción: ")

        if opcion_regional.isdigit():
            indice = int(opcion_regional) - 1

            if 0 <= indice < len(regionales):
                regional_seleccionada = regionales[indice][0]
            else:
                print("Opción de regional no válida")
                return
        else:
            print("Debes ingresar un número")
            return
        
        # Seleccionar centro según la regional de la base de datos
        
        cursor.execute("""
            SELECT idCentro, nombre
            FROM centros
            WHERE idRegional_FK = %s
            ORDER BY nombre
        """, (regional_seleccionada,))

        centros = cursor.fetchall()

        print("\nCentros disponibles:")

        for indice, centro in enumerate(centros, start=1):
            print(f"{indice}. {centro[1]}")

        opcion_centro = input("Selecciona una opción: ")

        if opcion_centro.isdigit():
            indice = int(opcion_centro) - 1

            if 0 <= indice < len(centros):
                centro_seleccionado = centros[indice][0]
            else:
                print("Opción de centro no válida")
                return
        else:
            print("Debes ingresar un número")
            return
        
        #Selecciona una area al centro relacionado

        cursor.execute("""
            SELECT MIN(idarea) AS idarea, nombrearea
            FROM area
            WHERE idCentro_FK = %s
            AND activo = 'Si'
            AND nombrearea IN (%s, %s)
            GROUP BY nombrearea
            ORDER BY nombrearea
        """, (centro_seleccionado, "Aseguramiento de calidad", "Tecnologías de la Información y Comunicación (TIC)"))

        areas = cursor.fetchall()

        print("\nÁreas disponibles:")

        for indice, area in enumerate(areas, start=1):
            print(f"{indice}. {area[1]}")

        opcion_area = input("Selecciona una opción: ")

        if opcion_area.isdigit():
            indice = int(opcion_area) - 1

            if 0 <= indice < len(areas):
                area_seleccionada = areas[indice][0]
            else:
                print("Opción de área no válida")
                return
        else:
            print("Debes ingresar un número")
            return
                
        #Selecciona un rol de la base de datos
        cursor.execute("""
            SELECT idRoles, nombreRol
            FROM roles
            WHERE nombreRol IN (%s, %s, %s, %s, %s, %s)
            ORDER BY nombreRol
        """, ("Aprendiz", "Instructor", "Aseguramiento de calidad", "egresado", "líder etapa productiva", "subdirector"))

        roles = cursor.fetchall()

        print("\nSelecciona tu rol:")

        for indice, rol in enumerate(roles, start=1):
            print(f"{indice}. {rol[1]}")

        opcion_rol = input("Selecciona una opción: ")

        if opcion_rol.isdigit():
            indice = int(opcion_rol) - 1

            if 0 <= indice < len(roles):
                rol_seleccionado = roles[indice][0]
            else:
                print("Opción de rol no válida")
                return
        else:
            print("Debes ingresar un número")
            return
        
        
        usuario = modelo.Usuario(nombre, apellidos, tipo_documento, numero_documento, email, password, regional_seleccionada, rol_seleccionado, centro_seleccionado, area_seleccionada)
        registro = usuario.registrar()
        
        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre} te has registrado con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")
        
    # Aqui inicia el login
    
    def login(self):
        console.print("\n[cyan]================================[/cyan]")
        console.print("[bold]     Bienvenido a ARC [/bold]")
        console.print("[cyan]================================[/cyan]")
        console.print("\n       Inicio de sesión\n")
        print("\nVale!! Identificate en el sistema...")
        
        try:
            email = input("digita tu gmail: ")
            password = input("digita tu contraseña: ")

            usuario = modelo.Usuario(email=email, password=password)
            login = usuario.identificar()

            if login is not None:
                print("\nHas ingresado correctamente a ARC")

                navegacion = menu.Menu()
                navegacion.inicio(login)
            else:
                print("Correo o contraseña incorrectos")
                
                
        except Exception as e:
            
            #print(type(e))    
            #print(type(e).__name__)
            print(f"login incorrecto !! intentalo mas tarde") 
            
    def proximasAcciones(self, usuario):
        print("""
        Opciones disponibles:
        - Registro calificado (1)
        """
        )
        
        accion = input("¿que quieres hacer?: ")
        hazEl = menu.acciones.Acciones()
        
        if accion == "1":
            hazEl.Registro_calificado(usuario)
            self.proximasAcciones(usuario)
            
            print(f"Ok {usuario[1]}, hasta pronto!!...")
            exit()       