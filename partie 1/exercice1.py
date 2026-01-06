phrase = input("Entrez une phrase : ")
print("Capitalize :", phrase.capitalize())
print("Casefold :", phrase.casefold())

mot = input("Mot à compter : ")
print(f"Occurrences de '{mot}' :", phrase.count(mot))

start = input("Mot de début à vérifier : ")
end = input("Mot de fin à vérifier : ")
print("Commence par :", phrase.startswith(start))
print("Se termine par :", phrase.endswith(end))