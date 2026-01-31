estudiante = ["Pedro", "Laura", "Maria"]
materias = ["python", "Javascript"]
notas = [98,81,88]

for estudiante,materias,nota in zip(estudiante,materias,notas):
print(f" {estudiante}-{materias}:{nota}")