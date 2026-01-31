def imprimir_tabla (numero):
    print(f"\nTabla del {numero}")
    for i in range(1,11):
        resultado = numero * i
        print(f"{numero} por {i} es igual a {resultado}")

imprimir_tabla(5)

def contar_vocales(texto):
    contador = 0
    vocales = "aeiou"

    for letra in texto:
        if letra in vocales:
            contador += 1

    return contador

frase = input("Digite uma frase: ")
total = contar_vocales(frase)
print(total)