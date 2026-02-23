#istruzione if
VotoString=input("Digita voto intero: ")
voto=int(VotoString)

if voto>=6:  #non si usano le graffe, solo l'indentazione
    #caso vero
    print("Promosso")
else:
    #caso falso
    print("bocciato")