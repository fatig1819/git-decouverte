#Exercices guidés
#1
n = 1
while n <=3:
  print("n à la sortie :", n)

#2
for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)

#3
while True:
    mot=input("demande un mot  :")
    if mot=="stop":
           break
           print(mot)    

    