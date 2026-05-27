#E4_MRES
# Direccionario en Python

frutas = {'Plátano':1.35, 'Manzana':0.8, 'Pera':0.85, 'Naranja':0.7}
fruta = input(" ¿Qué fruta quieres ? ").title()
kg = float(input(" ¿Cuántos kilos ?"))
if fruta in frutas:
    print(kg, 'Kilos de', fruta, 'valen Q. ', frutas[fruta]*kg)
else:
    print("Lo siento, la fruta", fruta, "no está disponible.")
