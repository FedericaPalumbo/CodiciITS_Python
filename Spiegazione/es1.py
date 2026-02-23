#commento su una riga
print ("sacramento")

#il tipo di dati non è necessario definirlo
#quindi python non è fortemente tipizzato

messaggio="ciao"
print(messaggio)

messaggio2:str  #specifica che la variabile 'messaggio2' è una stringa
quantita=10   #number
prezzoVenditaUnitario= 4.5  #number float
pagato=True #boolean
imponibile=quantita*prezzoVenditaUnitario
iva=imponibile*0.22
totale=imponibile+iva
Messaggio3="Totale da pagare: "+str(totale) #in messaggio3 per poter creare una variabile stringa concatenando un number: il number va prima convertito in stringa
print(Messaggio3)