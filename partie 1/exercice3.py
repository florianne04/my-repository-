texte = input("Texte à justifier : ")
print("Centré :", texte.center(30, '-'))
print("Justifié à gauche :", texte.ljust(30, '-'))
print("Justifié à droite :", texte.rjust(30, '-'))

nombre = input("Nombre à remplir avec zéros : ")
print("Zfill :", nombre.zfill(8))