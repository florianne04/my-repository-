from datetime import datetime, timedelta

maintenant = datetime.now()
print("Date et heure actuelles :", maintenant)
print("Format JJ/MM/AAAA :", maintenant.strftime("%d/%m/%Y"))
