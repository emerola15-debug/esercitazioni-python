'''Programma che chiede all'utente di inserire le temperature di 5 giorni e ne restituisce le differenze stampando la differenza massima'''
tempNapoli = 5*[0]
tempMilano = 5*[0]
for i in range (0,len(tempNapoli)):
    tempNapoli [i] = int(input("inserisci la temperatura di Napoli: ")) # qui si inseriscono i valori che escono nel terminal
for i in range (0,len(tempMilano)):
     tempMilano [i] = int(input("inserisci la temperatura di Milano: ")) # qui si inseriscono i valori che escono nel terminal
differenza = 5*[0]
for i in range (0,5):
     differenza [i] = tempNapoli [i] - tempMilano [i]
     if differenza [i] < 0:
       differenza [i] = differenza[i] * (-1)
    # print ("le differenze tra le 2 città sono le seguenti", differenza[i])
massimo = differenza[0]
for i in range (0,5):
    if differenza[i] > massimo:
        massimo = differenza [i]
print ("La differenza massima è", massimo)

