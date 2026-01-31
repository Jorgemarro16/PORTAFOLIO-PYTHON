palabra = ("hola","programación","si")

print(min(palabra))
print(max(palabra))

print(min(palabra, key=len))
print(max(palabra, key=len))