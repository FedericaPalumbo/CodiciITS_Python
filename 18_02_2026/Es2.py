# dati 2 numeri interi  in input (diversi)
# ti dice qual è il più grande dei due

n1=float(input("Dammi un numero"))
n2=float(input("Dammi un numero"))
if n1>n2:
    print("Il numero maggiore è: ", n1)
else:
    if n1==n2:
        print("I 2 numeri sono uguali: ")
    else:
        print("Il numero maggiore è: ", n2)