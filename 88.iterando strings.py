palabra = "Python"

for letra in palabra:
    print(f"Letra: {letra}")

texto = "hola mundo"

contador = 0
for caracter in texto:
    if caracter.lower() in "aeiou":
        contador +=1
        print(f"Vocal encontrada: {caracter}")

print(f"/n total de vocales: {contador}")

nombre = "FIBONACCI"

for i, letra in enumerate(nombre):
    print(letra*i+1)