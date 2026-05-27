#E11 MRES
# Diccionario en Python

monedas = {'Euro': '€', 'Dollar': '$', 'Yen': '¥', 'Quetzal': 'Q' }
moneda = input(" Introduce una divisa: ")
print(monedas.get(moneda.title(), " La divisa no esta. "))

