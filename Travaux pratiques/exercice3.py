def analyser_liste(nombres):
    total = sum(nombres)
    moyenne = total / len(nombres)
    maximum = max(nombres)
    print("Somme :", total)
    print("Moyenne :", moyenne)
    print("Maximum :", maximum)

liste_input = input("Entrez des nombres séparés par des espaces : ")
nombres = list(map(int, liste_input.split()))
analyser_liste(nombres)
