essaie=0
while True:
    nombre=int(input("le nombre secret:"))
    essaie+=1
    if nombre > 37:
     print("nombre trop grand ")
    elif nombre <37:
     print("nombre Trop petit ")
    else:
      print(f"Bravo, trouvé en {essaie}")  
      break