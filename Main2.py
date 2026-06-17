nombre = input("Cuál es tu nombre? ")

edad = int(input("Cuántos años tienes? "))

edadproxima = edad + 1

print("Hola,", nombre, "en un año tendrás", edadproxima, "años")
# Tarea #2
palabra = input("Ingresa una palabra: ").lower()
vocales = "aeiou"
contador = 0

for letra in palabra:
    if letra in vocales:
        contador += 1

print("Número de vocales:", contador)
