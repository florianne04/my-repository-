from datetime import datetime, timedelta

maintenant = datetime.now()
chaine_date = input("Entrez une date (JJ/MM/AAAA) : ")
objet_date = datetime.strptime(chaine_date, "%d/%m/%Y")
print("Objet datetime :", objet_date)
print("Heure actuelle :", maintenant.strftime("Heure : %H:%M:%S"))
