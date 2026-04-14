import random

path = "palavras_forca.txt"

def aleatorio():
    lista_palavras = [];
    with open(path, 'r') as file:
        for line in file:
            lista_palavras.append(line.strip())
    return lista_palavras[random.randint(0,99)]
