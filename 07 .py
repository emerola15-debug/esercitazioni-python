'''Programma che prende in input i voti di 3 materie (storia,italiano,matematica) e mi dice se ci sono dei 10'''
def creaarray():
    n = int(input("inserisci la dimensione dell'array: "))
    vettore = n * [0]
    for i in range (0, n):
        vettore[i] = int(input("inserisci un valore dell'array: "))
    return vettore

def cercainarray(vettore, x):   #parametri formali, in questo caso sono generici
  for i in range (0, len (vettore)):
   if vettore[i] == x:
    return True 
   else:
    return False

print ("scrivi i voti di storia: ")
storia = creaarray() 
risultatostoria = cercainarray (storia,10)
print ("scrivi i voti di matematica: ")
matematica = creaarray() 
risultatomatematica = cercainarray (matematica,10)
print ("scrivi i voti di italiano: ")
italiano = creaarray()
risultatoitaliano = cercainarray (italiano,10)
if risultatostoria == True:
   print ("Ci sono 10 in storia")
else:
   print ("Non ci sono 10 in storia")
if risultatoitaliano == True:
 print ("Ci sono 10 in Italiano")
else:
  print ("Non ci sono 10 in italiano")
if risultatomatematica == True:
   print ("Ci sono 10 in matematica")
else:
   print ("Non ci sono 10 in matematica")