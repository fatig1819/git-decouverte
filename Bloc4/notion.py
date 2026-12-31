#Exercices guidés
#2
#def double_affiche(x):
 #   print(x * 2)

#def double(x):
 #   return x * 2

#a = double_affiche(4)
#b = double(4)
#print("a =", a)
#print("b =", b, "et b + 1 =", b + 1)
#le probleme c'est aue la fonction print affiche mais ne retourne rien 
#3
#def double(x):
 #   return x * 2

#assert double(0) ==3
#assert double(4) == 8
#assert double(-1) == -2
#print("tout va bien") 
#le terminal affiche AssertionError
#4
def mention(note):
  if note<0 or note>20:
     return "Note invalide"
  elif note>=16:
    return"Très bien"
  elif note>=14:
     return"Bien"
  elif note>=12:
     return"Assez bien"
  elif note>=10 :
     return"Passable"
  elif note<10:
      return"Non admis"
  else:
    print("done")
print(mention(13))
print(mention(3))

