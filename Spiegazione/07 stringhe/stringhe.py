nome="tony "
eta= 36

print(f"Ciao, mi chiamo {nome} e ho {eta} anni.") #la f indica che è una f una stringa, cioè una stringa formattata

stringa= "ciao"
print(stringa)#stampa tutta la stringa

print(stringa*2)#stampa 2 volte

print("il primo carattere è:",stringa[0]) #stampa la prima lettera della stringa

print("la lunghezza è:",len(stringa)) #lughezza della striga

# metodo 1 
#stampa un carattere alla volta
for indice in range(0,len(stringa),1):
    print(stringa[indice])

#metodo 2
# stampo le singole lettere della stringa
for lettera in stringa:
    print(lettera)
