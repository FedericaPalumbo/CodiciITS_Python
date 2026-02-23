#chiedo in input il voto
voto= input("digita il voto tra 0 e 10: ")

#gestisco 3 casi
if int(voto)<=4:
    print("bocciato")
elif int(voto)>=6:
    print("promosso")
else:
    print("rimandato")