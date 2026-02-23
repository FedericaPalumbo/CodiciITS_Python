"""Chiedere all’utente quanti numeri interi vuole inserire.
Tramite un ciclo for con range(), permettere all'utente di inserire ciascun numero.

1)Contare quanti numeri sono positivi, quanti negativi e quanti uguali a zero.
2)Trovare il numero massimo e il numero minimo.
3)Calcolare la media dei numeri
4)visualizzare un riepilogo (conteggio positivi, conteggio negativi, conteggio zeri, max, min, media)
"""

cont=int(input("Quanti numeri vuoi inserire? "))
positivi=0
negativi=0
zero=0
numero=int(input("Inserisci il num numero: 1"))
num_max=numero
num_min=numero
if numero>0:
    positivi=positivi+1
elif numero==0:
    zero=zero+1
else:
    negativi=negativi+1
somma=numero
for contatore in range(2, cont+1, 1):
    numero=int(input(f"Inserisci il num numero: {contatore}"))
    if numero>0:
        positivi=positivi+1
    elif numero==0:
        zero=zero+1
    else:
        negativi=negativi+1
    
    if numero>num_max:
        num_max=numero
    
    if numero<num_min:
        num_min=numero
    somma=somma+numero

media=somma/cont

print("Contatore positivi: ", positivi)
print("Contatore negativi: ", negativi)
print("Contatore zero: ", zero)
print("max: ", num_max)
print("min: ", num_min)
print("media: ", media)

