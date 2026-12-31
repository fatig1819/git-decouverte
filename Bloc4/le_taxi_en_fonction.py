def prix_course(comptur,heure):
    if heure<=6 or heure>=20:
        return(comptur*1.5)
    else:
     return comptur
print(prix_course(10, 19))
print(prix_course(10, 20))
print(prix_course(10, 5))
assert (prix_course(10, 19))==10
assert (prix_course(10, 20))==15.0
assert (prix_course(10, 5))==15.0
