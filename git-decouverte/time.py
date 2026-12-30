second=int(input("entrer la valeur du sec:"))
heure=second//3600
reste=second%60
min=reste//60
s=reste%60
print(f"{heure}h {min}min {s}s ")