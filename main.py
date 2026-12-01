"""
Proyecto python en mysql por consola
- Abrir un asistente
- Login o registrar 
- si elegimos registro creara un un usuario en la base de datos
- si elegimos login, identifica al usuario y muestra su respectivo menu
"""
from usuarios import acciones

print("""
Acciones disponibles:
    - registro      
    - login
    - Salir
""")

hazel = acciones.Acciones()

accion = input("¿que quieres hacer?: ")

if accion == "registro":
    hazel.registro()
    
elif accion == "login":
    hazel.login()
    
elif accion == "salir":
    print("¡Hasta pronto!")