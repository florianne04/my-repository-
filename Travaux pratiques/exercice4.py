import math

def arrondi(nombre, decimales=2):
    facteur = 10 ** decimales
    return math.ceil(nombre * facteur) / facteur
