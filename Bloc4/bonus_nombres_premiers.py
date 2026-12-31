def est_premier(n):
    cp=0 
    for i in range(2,n+1):
     if est_premier(i):
       cp=cp+1
    return cp
print(est_premier(91))
print(est_premier(97))