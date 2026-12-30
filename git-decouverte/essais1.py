#Se présenter
Prénom =input("donner ton prenom : ")
Âge = int(input("donner ton age : "))
print(f"Bonjour {Prénom},tu as {Âge} ans ")
#Distance entre deux points
import math
x1 = float(input ("x1: ") )
y1 = float(input ("y1 : ") )
x2 = float(input ("x2 : ") )
y2 = float(input ("y1 :") )
distance=math.sqrt((x1-x2)**2+(y2-y1)**2)
print(f"Distance :{distance:.2f}")

