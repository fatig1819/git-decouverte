#Exercices guidés
#1
nombre=int(input("donner un nombre : "))
if nombre %2==0:
    print("le nombre est pair ")
elif nombre % 2==1:
    print("le nombre est impair")
else:
    print("done")
#2    
age = 19
if age >= 18:
    print("majeur")
elif age <18:
     print("mineur")
else:
    print("done")    
#3
note = 16
if note >= 10:
    print("bien")
elif note >= 14:
    print("passable")
else:
    print("non admis")
#l'ordre des tests est important 
#4
note=int(input("donner un la note : "))
if note >=0 and note <=20:
    print("yes ")
elif note <0 or note >20:
    print("no ")
else:
    print("done")




