'''|
Que valide si una persona puede entrar a una discoteca, beber
1.Que sea mayor de edad y podrá beber
2.Solo los mayores pueden entrar en la disco
3. Los mayores de 30 no pueden entra en la disco
4.Los de 20 y 25 tienen entrada gratis
Crea un programa que corresponad a estas preguntas

'''

edad = int(input("Ingrese su edad: "))
diccionario = {True:"si", False:"no"}
print(f"Puede beber? {edad>=18}")
print(f"Pueden entrar: {edad>=18 and edad<=30}")
print(f"Tiene entrada gratis?: {edad in (20,25)}")