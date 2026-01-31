class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

class Cliente(Persona):

    def __init__(self, nombre, apellido, numero_cuenta, balance=0):
        super(). __init__(nombre,apellido)

        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f""""
{"="*50}
INOFRMACIÓN DEL CLIENTE
NOmbre= {self.nombre}  {self.apellido} 
Numero de CUenta= {self.numero_cuenta} 
Balance Actual= {self.balance} 
{"="*50}
"""
    def depositar(self, monto):
        self.balance += monto
        print(f"\n Deposito exitoso de Q {monto:.2f}")
        print(f"Nuevo balance: Q.{self.balance:.2f}")

    def retirar(self, monto):
        if monto > self.balance:
            print(f"\nFondos insuficientes")
            print(f"\Balance actual: Q.{self.balance:.2f}")
            print(f"Intentaste retirar: Q.{monto:.2f}")
        else:
            self.balance -= monto
            print(f"\nRetiro exitoso de Q.{monto:.2f}")
            print(f"Nuevo balance: Q.{self.balance:.2f}")

    def crear_cliente():

        print("\n + "="*50")
        print("Binevenido al banco")
        print("="*50)
        print("\n Por Favor,ingrese tis datos para crear tu cuenta:\n")

        nombre = input("Ingrese su nombre: ")
        apellido = input("Ingrese su apellido: ")
        numero_cuenta = input("Ingrese su numero de cuenta: ")

        deposito_inicial = float(input("Ingrese su deposito inicial(Ptrsiona 0 para omitir): "))

        cliente = Cliente(nombre, apellido,numero_cuenta, deposito_inicial)

        print("\nCuenta creada exitosamente")

        return cliente

    def inicial ():

        mi_cliente = crear_cliente()

        while True:
            print("\n" + "="*50)
            print("MENU PRINCIPAL ")
            print("="*50)
            print("1.Depositar")
            print("2.Retirar")
            print("3. Ver balance")
            print("4. Salir")
            print("=" * 50)

            opcion = input("\nIngrese su opcion (1 - 4): ")

            if opcion == "1":
                print("\n--- DEPOSITO ---")
                monto = float(input("Monto a depositar: Q"))
                mi_cliente.depositar(monto)

            elif opcion == "2":
                print("\n--- RETIRO ---")
                monto = float(input("Monto a depositar: Q"))
                mi_cliente.retirar(monto)

            elif opcion == "3":
                print(mi_cliente)

                elif opcion == "4":
                    print("\n" + "="*50)
                    print("Gracias por usar nuestro banco:")
                    print(mi_cliente)
                    print("Hasta Pronto")
                    print("="*50)
                    break
                else:
                    print("\nOpcion invalido. Selecciona 1,2,3 o 4")

    inicio()


