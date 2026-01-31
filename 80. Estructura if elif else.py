nota = int(input("Ingrese su nota: "))

if nota >= 90:
    print("Excelente A")
elif nota >= 80:
    print("Muy bien B")
elif nota >= 70:
    print("Aprobado C")
elif nota >= 60:
    print("Debes Mejorar D")
else:
    print("Calificación F")
    print("Reprobado")

print(f"Tu nota es {nota}")