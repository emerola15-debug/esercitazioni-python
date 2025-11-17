'''Programma che chiede in input all'utenete la temperatura di 2 città per una settimana. successivamente calcola per ciascuna città quante volte fa freddo (meno di 5 gradi)'''
Milano = 7*[0] 
Napoli = 7*[0]
freddoMilano = 0
freddoNapoli = 0
for i in range (0,7):
    Milano [i] = int(input("inserisci la temperatura di Milano: ")) #riempi1Array
    if Milano [i] < 5:
        freddoMilano = freddoMilano + 1
for i in range (0,7):
    Napoli [i] = int(input("inserisci la temperatura di Napoli: ")) #riempi2Array 
    if Napoli [i] < 5:
        freddoNapoli = freddoNapoli + 1
print ("A Milano ha fatto freddo", freddoMilano)
print ("A Napoli ha fatto freddo", freddoNapoli)        