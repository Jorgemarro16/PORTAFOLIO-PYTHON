opcion = input("Ingresa el día de la semana").lower().strip()

match opcion:
    case "lunes":
        print("A trabajar")
    case "martes":
        print("A trabajar día 2")
    case "miercoles":
        print("A trabajar día 3")
    case "jueves":
        print("A trabajar día 4")
    case "viernes":
        print("A trabajar ultimo día")
    case "sabado":
        print("Dia sabado")
    case "domingo":
        print("Dia domingo")
