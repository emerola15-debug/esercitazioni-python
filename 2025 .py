''' Programma che chiede in input n punteggi e aggiusta punteggio se  le insufficienze sono 50% dell'esame allora si alza il voto di 3 a tutti'''
quantità = int(input("inserisci quanti voti vuoi inserire: "))
voti = quantità*[0]
insufficienza = 0
for i in range (0, quantità):
    voti[i] = int(input("inserisci i voti: "))
    if voti[i] < 18:
       insuff = insuff + 1 
if insuff > quantità/2:
    for i in range (0, quantità):
        voti [i] = voti[i] + 3
        print (voti(i)) 
