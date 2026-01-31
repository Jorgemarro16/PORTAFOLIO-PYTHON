usuarios = ("admin","root","Carlos","Luis")
usuario = input("Ingrese su usuario: ")
password = input("Ingrese su contraseña: ")

if usuario in usuarios and password == "python123":
    print("Login exitoso")
    print("Bienvenido a tu cuenta")
else:
    print("Usuario o password incorrecto:")