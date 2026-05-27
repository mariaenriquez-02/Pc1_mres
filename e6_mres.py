#E6 MRES
# Diccionario en Python

curso = {'Matemáticas': 6, 'Física': 4, 'Química': 5}
total_creditos = 0
for asignaruta, creditos in curso.items():
    print(asignaruta, 'tiene', creditos, 'créditos')
    total_creditos += creditos
print("Número total de créditos del curso. ", total_creditos)
