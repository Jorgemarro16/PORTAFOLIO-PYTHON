def mostrar_personas(**kwargs):
    print("===INFORMACION==")
    for clave, valor in kwargs.items():
        print(f"{clave}, {valor}")

mostrar_personas(nombre= "Ana",edad=18,ciudad="Antigua Guatemala")