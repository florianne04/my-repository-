phrase = input("Entrez une phrase : ")

ancien = input("Mot à remplacer : ")
nouveau = input("Nouveau mot : ")
print("Phrase modifiée :", phrase.replace(ancien, nouveau))

mots = phrase.split()
print("Liste de mots :", mots)
print("Mots joints :", ", ".join(mots))

chaine_test = input("Entrez une chaîne alphanumérique : ")
print("Est alphanumérique ?", chaine_test.isalnum())