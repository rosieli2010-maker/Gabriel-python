meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "BUENAS":"Un saludo comun",
            "XD":"Una manera de expresar risa"
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

for i in range(1):
    print(meme_dict)


if word in meme_dict.keys():
    print(meme_dict[word])
    # ¿Qué debemos hacer si se encuentra la palabra?
else:
    print("esa palabra no la tenemos en el diccionario")
    # ¿Qué hacer si no se encuentra la palabra?
