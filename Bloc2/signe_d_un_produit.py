nombre1=int(input("donner le nombre1:"))
nombre2=int(input("donner le nombre2:"))
produit=nombre2*nombre1
if nombre1>0 and nombre2>0 or nombre1<0 and nombre2<0:
    print("le produit est positif")
elif  nombre2>0 and nombre1<0 :
    print("le produit est negatif")
else:
    print("produit null")