from datetime import datetime, timedelta

maintenant = datetime.now()
dans_7_jours = maintenant + timedelta(days=7)
print("Dans 7 jours :", dans_7_jours.strftime("%d/%m/%Y"))

date1 = datetime.strptime("01/01/2025", "%d/%m/%Y")
date2 = datetime.strptime("15/01/2025", "%d/%m/%Y")
difference = date2 - date1
print("Différence en jours :", difference.days)
