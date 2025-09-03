
meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Una forma de reirse",
            "BRO": "Una forma de decirle a un amigo",
            "SKIBIDI": "Otra manera de decirle a un amigo"
            } 

word = input("Escribe una palabra que no entiendas (): ").upper()

if word in meme_dict.keys():
    print("el significado es", meme_dict[word])
    
else:
    print("No encontre la palabra en el diccionario")
