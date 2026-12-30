Prix_compteur=float(input("donner le prix: "))
heure=int(input("donner l'heure(0-23) :"))
if Prix_compteur<0:
  print("le prix invalide")
elif heure<0 and heure>23:
  print( "donne le message erreur")
elif heure >=20 or heure<6:
 prix_payer =Prix_compteur*1.5
 print(f"le prix a payer est { prix_payer}DH")
else:
  print("le prix payer{Prix-compteur}")