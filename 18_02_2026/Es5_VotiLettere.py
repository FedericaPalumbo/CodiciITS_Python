#chiede in input un numero (voto)
#e restituisce la lettera
voto=float(input("Dammi un voto"))
if voto<=100 and voto >=90:
    print("A")
elif voto <90 and voto>=80:
    print("B")
elif voto <80 and voto>=70:
    print("C")
elif voto <70 and voto>=60:
    print("D")
else:
    print("F")