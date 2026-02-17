meme_dict = {
            "CRINGE": "algo excepcionalmente raro o embarazoso",
            "LOL": "una respuesta común a algo gracioso",
            }


word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    print("La palabra", word, "se usa para", meme_dict[word])# ¿Qué debemos hacer si se encuentra la palabra?
else:
    print("No tenemos esa palabra en el diccionario")
