meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso.",
    "LOL": "Una respuesta común a algo gracioso."
}

print("¡Bienvenido al Diccionario!")

word = input("Escribe una palabra que no entiendas (en mayúsculas): ").upper()

if word in meme_dict:
    print(meme_dict[word])
else:
    print("Lo siento, esa palabra no está en nuestro diccionario todavía.")
