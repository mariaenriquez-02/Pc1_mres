#E2 MRES
# Diccionario en Python

#Esta es la solucion numero dos para el ejercicio uno
monedas = {'Euro': '€', 'Dollar': '$', 'Yen': '¥', 'Quetzal': 'Q' }
moneda = input(" Introduce una divisa: ")
if moneda.title() in monedas:
    print(monedas[moneda.title()])
else:
    print(" La divisa no esta. ")