numeros = [1,2,3,4,5]

for numero in numeros:
    print(numero)

nombres = ["Ana", "Carlos", "María", "Pedro"]
for nombre in nombres:
    print(f"Hola {nombre}!")

precios = [100,200,300,400,500]
for precio in precios:
    descuento = precio * 0.10
    precio_final = precio - descuento
    print(f"Precio: Q.{precio} - Descuento: {descuento}")
    print(f"Precio final: Q.{precio_final}")