note_du_bac=float(input ("Note sur 20:"))
if note_du_bac <0 or note_du_bac>0:
    print(" Note invalide")
elif note_du_bac>=16:
    print("Très bien")
elif note_du_bac>=14:
    print("Bien")
elif note_du_bac>=12:
    print("Assez bien")
elif note_du_bac>=10 :
    print("	Passable")
elif note_du_bac<10:
    print("Non admis")
else:
    print("done")
