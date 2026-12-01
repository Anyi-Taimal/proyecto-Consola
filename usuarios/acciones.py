import usuarios.usuarios as modelo


class Acciones:
    
    def registro(self):
        print("\nOK!! Vamos a registrarte en el sistema...")
        
        nombre = input("¿Cual es tu nombre?: ")
        apellidos = input("¿Cuales son tus apellidos?: ")
        email = input("digita tu gmail: ")
        password = input("digita tu contraseña: ")

        usuario = modelo.Usuario(nombre,apellidos,email,password)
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