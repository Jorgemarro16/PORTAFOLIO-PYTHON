def sumar_todos(*args):
    total = 0
    for num in args:
        total += num
    return total

print(sumar_todos(8,7,5,2))