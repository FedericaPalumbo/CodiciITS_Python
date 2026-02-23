"""
chiede 3 numeri Interi in input
compresi fra 0 e 10 estremi inclusi (non occorre verificare validità)
tramite interfaccia testuale disegna un diagramma a 3 barre orizzontali
esempio:

dati in input:
numero1=7
numero2=3
numero3=10

output:
numero1: xxxxxxx
numero2: xxx
numero3: xxxxxxxxxx
"""

n1=int(input("dammi il primo numero"))
n2=int(input("dammi il secondo numero"))
n3=int(input("dammi il terzo numero"))

#n1
print("numero1: ",  end="\t")
for contatore in range(1, n1+1, 1):
    print("*", end="\t")

#n2
print()
print("numero2: ",  end="\t")
for contatore in range(1, n2+1, 1):
    print("*", end="\t")

#n3
print()
print("numero3: ",  end="\t")
for contatore in range(1, n3+1, 1):
    print("*", end="\t")
