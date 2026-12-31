def factorielle(n):
    RES=1
    for i in range(1,n+1):
        RES=RES+i
print(factorielle(5))
print(factorielle(0))


def est_carre_parfait(nombre):
    for i in range(1,nombre):
     if i*i==nombre:
       return True
    return False
print(est_carre_parfait(49))
