Article= input("article:")
Prix =float(input("prix de la  article : "))
Quantité =int(input("quantite des articles : "))
total=Prix*Quantité
print(f"total est:{total}DH  ")
Remise=total* 10 / 100
print(f"remise est:{Remise}DH    ")
payer=total-Remise
print(f"À payer :{payer}DH ")


