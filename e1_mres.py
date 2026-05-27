#E1 MRES
# Diccionario en Python


# Podemos poner el diccionario de la divisa
monedas = {'Euro': '€', 'Dollar': '$', 'Yen': '¥', 'Quetzal': 'Q' }
moneda = input(" Introduce una divisa: ")
print(monedas.get(moneda.title(), " La divisa no esta. "))
#Se IMPRIME EN PANTALLA LA DIVISA TOTAL
