'''Programma che chiede in input all'utente quanti punteggi d'esame inserire, li registra e calcola qunti di questi punteggi sono sufficienti, quanti insufficienti e quanti sono 30 o 30 lode'''

quantità = int(input("Scrivi quanti voti vuoi inserire: "))
i = 0
insufficienti = 0
eccellenti = 0
while i < quantità:
    voti = int(input("inserisci il voto: "))
    if voti < 18:
        insufficienti = insufficienti + 1
    if voti > 29:
        eccellenti = eccellenti + 1
    i = i + 1
print ("In numero di esami insufficienti è:", insufficienti) 
print ("In numero di esami sufficienti è:", quantità - insufficienti) 
print ("In numero di esami eccellenti è:", eccellenti)