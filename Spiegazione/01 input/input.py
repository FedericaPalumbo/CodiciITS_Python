#input dalla tastiera
PrezzoVenditaUnitarioString=input("digita prezzo di vendita: ")
prezzoVenditaUnitario=float(PrezzoVenditaUnitarioString)

QuantitaString=input("digita quantita: ")
Quantita=float(QuantitaString)

imponibile=prezzoVenditaUnitario*Quantita
print("Imponibile: ", imponibile)