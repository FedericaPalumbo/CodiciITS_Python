#utile perdita o pareggio:
ricavi= float(input("Inserisci i ricavi"))
costi=float(input("Inserisci i costi"))

if ricavi>costi:
    utile=ricavi-costi
    print("utile: ",utile)
elif ricavi==costi:
    print("pareggio")
else:
    perdita=costi-ricavi
    print("perdita: ", perdita)