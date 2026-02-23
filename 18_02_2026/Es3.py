# chiedere in input ricavi e costi (diversi)
# e in output dire  se azienda è in utile o perdita
# per esempio:
# ricavi=23000 costi=24000  -> perdita=1000
# ricavi=28000 costi=20000  -> utile=8000

ricavi=float(input("Dammi i ricavi"))
costi=float(input("Dammi i costi"))

if ricavi>=costi:
    utile=ricavi-costi
    print("utile: ",utile)
else:
    perdita=costi-ricavi
    print("perdita: ", perdita)