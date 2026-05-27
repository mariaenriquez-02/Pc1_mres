#E3 MRES
# Diccionario en Python

nombre = input(" ¿Cómo te llamas?")
edad = input('¿Cuántos años tienes?')
direccion = input(' ¿Cuál es tu dirección?')
telefono = input(" ¿Cuál es tu número de teléfono?")
clave = input(" ¿Cuál es tu clave?")
persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono, 'clave': clave}

print(persona['nombre'], 'tiene', persona['edad'], 'años vive en', persona['direccion'], 'y su número de teléfono es', persona['telefono'], 'la clave de ella es', persona['clave'])

