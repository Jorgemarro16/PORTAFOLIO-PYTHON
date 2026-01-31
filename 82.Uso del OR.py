dia = input("¿Que dia es hoy?").upper().strip()

if dia == "Sabado" or dia == "Domingo":
    print("Es fin de semana")
    print("Puedes descansar")
else:
    print("Es dia laboral")
    print("A chambear")