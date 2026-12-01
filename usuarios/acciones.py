import usuarios.usuarios as modelo
import usuarios.conexion as conexion

class Acciones:
    
    def registro(self):
        print("\nBienvenido al registro para autoevaluación")
        
        connect = conexion.conectar()
        cursor = connect[1]
        
        nombre = input("¿Ingresa tus nombres?: ")
        apellidos = input("¿Ingresa tus apellidos tus apellidos?: ")
        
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
            ORDER BY nombreRegional
        """)

        regionales = cursor.fetchall()

        print("\nSelecciona tu regional:")

        for regional in regionales:
            print(f"{regional[0]}. {regional[1]}")
                    
        id_regional = input("Ingresa el número de tu regional: ")
        regional_seleccionada = None

        for regional in regionales:
            if str(regional[0]) == id_regional:
                regional_seleccionada = regional[0]
                break

        if regional_seleccionada is None:
            print("Opción de regional no válida")
            return

        
        # Seleccionar centro según la regional de la base de datos
        
        cursor.execute("""
            SELECT idCentro, nombre
            FROM centros
            WHERE idRegional_FK = %s
            ORDER BY nombre
        """, (id_regional,))

        centros = cursor.fetchall()

        print("\nCentros disponibles:")

        for centro in centros:
            print(f"{centro[0]}. {centro[1]}")
            
        opcion_centro = input("Ingresa el número del centro que deseas: ")

        centro_seleccionado = None

        for centro in centros:
            if str(centro[0]) == opcion_centro:
                centro_seleccionado = centro[0]
                break

        if centro_seleccionado is None:
            print("Opción de centro no válida")
            return
        
        #Selecciona una area al centro relacionado

        cursor.execute("""
            SELECT idarea, nombrearea
            FROM area
            WHERE idCentro_FK = %s
            AND activo = 'Si'
            ORDER BY nombrearea
        """, (centro_seleccionado,))

        areas = cursor.fetchall()

        print("\nÁreas disponibles:")

        for area in areas:
            print(f"{area[0]}. {area[1]}")
            
        opcion_area = input("Ingresa el número del área que deseas: ")

        area_seleccionada = None

        for area in areas:
            if str(area[0]) == opcion_area:
                area_seleccionada = area[0]
                break

        if area_seleccionada is None:
            print("Opción de área no válida")
            return
        
        #Selecciona un rol de la base de datos

        cursor.execute("SELECT idRoles, nombreRol FROM roles ORDER BY nombreRol")
        roles = cursor.fetchall()

        print("\nSelecciona tu rol:")

        for rol in roles:
            print(f"{rol[0]}. {rol[1]}")
        
        opcion_rol = input("Ingresa el número del rol que deseas: ")

        rol_seleccionado = None

        for rol in roles:
            if str(rol[0]) == opcion_rol:
                rol_seleccionado = rol[0]
                break

        if rol_seleccionado is None:
            print("Opción de rol no válida")
            return
        
        
        
        
        usuario = modelo.Usuario(nombre, apellidos, tipo_documento, numero_documento, email, password, regional_seleccionada, rol_seleccionado, centro_seleccionado, area_seleccionada)
        registro = usuario.registrar()
        
        if registro[0] >= 1:
            print(f"\nPerfecto {registro[1].nombre} te has registrado con el email {registro[1].email}")
        else:
            print("\nNo te has registrado correctamente!!")
        
        
    def login(self):
        print("\nVale!! Identificate en el sistema...")
        
        try: 
            
            email = input("digita tu gmail: ")
            password = input("digita tu contraseña: ")
        
            usuario = modelo.Usuario('', '', email, password)
            login = usuario.identificar()
            
            if email == login[3]:
                print(f"\nBienvenid@ {login[1]}, ha ingresaso correctamente en el sistema el {login[5]}")
                self.proximasAcciones(login)
                
                
        except Exception as e:
            
            #print(type(e))    
            #print(type(e).__name__)
            print(f"login incorrecto !! intentalo mas tarde")        