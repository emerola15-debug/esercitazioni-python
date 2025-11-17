"Programma che chiede in input quanti numeri sommare e ne restituisce la somma"

numero = int(input("inserisci quanti numeri vuoi sommare: "))
somma = 0
i = 0
while i < numero:
    numeri = int(input("inserisci i numeri da sommare: "))
    somma = somma + numeri
    i = i + 1
print ("La somma vale", somma)
