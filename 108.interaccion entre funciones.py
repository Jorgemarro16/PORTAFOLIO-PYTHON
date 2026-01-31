def validador_edad(edad):
    if edad in range (5,100):
        return True
    return False

def validar_nombre(nombre):
    if len(nombre.strip()) > 0:
        return True
    return False

def crear_estudiante(nombre,edad):
    if not validador_edad(edad):
        return "Error: Edad Invalida"

    if not validar_nombre(nombre):
        return "Error: Nombre Invalida"

    estudiante = {
        "nombre": nombre,
        "edad": edad,
    }

    return estudiante

print(crear_estudiante("Jorge", 20))
print(crear_estudiante("Javier", 10))