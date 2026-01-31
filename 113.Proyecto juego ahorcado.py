import random

def obtener_ahorcado(errores):
    estados = [
        """
           ┌───────┐
           │       │
           │       
           │      
           │      
           │
        ═══╧═══════════
        """,
        """
           ┌───────┐
           │       │
           │      😵
           │      
           │      
           │
        ═══╧═══════════
        """,
        """
           ┌───────┐
           │       │
           │      😵
           │       │
           │      
           │
        ═══╧═══════════
        """,
        """
           ┌───────┐
           │       │
           │      😵
           │      /│
           │      
           │
        ═══╧═══════════
        """,
        """
           ┌───────┐
           │       │
           │      😵
           │      /│\\
           │      
           │
        ═══╧═══════════
        """,
        """
           ┌───────┐
           │       │
           │      😵
           │      /│\\
           │      / 
           │
        ═══╧═══════════
        """,
        """
           ┌───────┐
           │       │
           │      😵
           │      /│\\
           │      / \\
           │
        ═══╧═══════════
        """
    ]
    return estados[errores]

def mostrar_vidas(vidas_restantes,vidas_totales=6):
    corazonez_llenos = "❤️" *vidas_restantes
    corazonez_vacios = "🤷‍♂️" *(vidas_totales - vidas_restantes)
    return corazonez_llenos + corazonez_vacios

def mostrar_palabra (palabra, letras_adivinadas):
    resultado = ""
    for letra in palabra:
        if letra in letras_adivinadas:
            resultado += letra + " "
        else:
            resultado += " "
    return resultado

def jugar():
    palabras = [
        "python", "javascript", "programacion", "computadora", "algoritmo",
        "variable", "funcion", "bucle", "condicional", "estructura",
        "biblioteca", "modulo", "clase", "objeto", "herencia",
        "polimorfismo", "encapsulamiento", "compilador", "interprete"
    ]

    palabra = random.choice(palabras).upper()
    letras_adivinadas = set()
    letras_incorrectas = set()
    vidas = 6
    errores = 0


    print("\n"+"="*50)
    print("\t\t\t JUEGO DEL AHORCADO")
    print("\n"+"="*50)

    print(obtener_ahorcado(errores))
    print()
    print(f"\t\t\t: Vidas:{mostrar_vidas(vidas)}")")
    print(f"Palabra: {mostrar_palabra(palabra,letras_adivinadas)}")

    if letras_incorrectas:
        print(f" letras_adivinadas: {',',.join(sorted(letras_incorrectas}")
    if all(letra in letras_adivinadas for letra in palabra):
        print
        
        
        
    jugar()