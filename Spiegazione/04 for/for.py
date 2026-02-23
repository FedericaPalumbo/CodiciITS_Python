#ciclo for in Python che stampa i numeri da 1 a 10
#range(1, 11, 1) genera una sequenza di numeri da 1 a 10
#paramentri: start, stop (estremo escluso), step (se si omette vale 1)
#attenzione che l'estremo superiore 11 è escluso

print("ciclo for in Python che stampa un i numeri da 1 a 10 con step 1")
for contatore in range(1, 11, 1):
    print(contatore)

#ciclo for python stampare i numeri da 10 a 1
print("ciclo for in Python che stampa un i numeri da 10 a 1 con step -1")
for contatore in range(10, 0, -1):
    print(contatore)

print("ciclo for in Python che stampa un i numeri da 1 a 10 tutto su una riga")
for contatore in range(1, 11, 1):
    print(contatore, end="\t")

#break per uscire prima dal for
print("Break per uscire prima dal for: esco se contatore=5")
for contatore in range(1, 11, 1):
    print(contatore)
    if contatore==5:
        break   #output: 1 2 3 4 5

print("continue per saltare il codice in caso di un contenitore==5")
for contatore in range(1, 11, 1):
    if contatore==5:
        continue
    print(contatore) #output: 1 2 3 4 6 7 8 9 10

