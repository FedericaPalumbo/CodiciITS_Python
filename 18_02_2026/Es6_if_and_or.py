"""
scrivi un programma che chiede all’utente:

Nome del cliente (str)
Cognome del cliente (str)
Età (int)
Categoria cliente (str) → può essere "base", "silver" o "gold"
Importo totale dell’ordine (float)
Codice promozionale (str) → "PROMO2025" o "NO"

----------------------------------------------------------

Calcola uno sconto di base in base alla categoria:
"base" → nessuno sconto
"silver" → 10%
"gold" → 20%

Se l’età è inferiore a 18 o superiore a 70, aggiungi 5% di sconto extra.
Se l’importo è maggiore di 200€ e il cliente è "gold", aggiungi 5% di sconto fedeltà.
Se il codice promozionale è "PROMO2025" e l’importo iniziale è almeno 100€, aggiungi 10% di sconto.

Attenzione: se l’importo è minore di 20€, nessuno sconto viene applicato, indipendentemente dalle condizioni.

Stampa:
Nome del cliente
Cognome del cliente
Età
Categoria cliente
Importo totale dell’ordine
Sconto totale
Totale finale da pagare
"""
nome=str(input("Dammi il nome "))
cognome=str(input("Dammi il cognome "))
eta=int(input("Dammi l'età "))

catCliente=str(input("Dammi la categoria del cliente (base, silver o gold)"))
#controllo se la categoria è esistente
while catCliente!="base" and catCliente!="silver" and catCliente!="gold":
    print("Categoria Cliente inesistente: ritenta ")
    catCliente=str(input("Dammi la categoria del cliente (base, silver o gold)"))

totaleOrdine=float(input("Dammi il totale dell'ordine effettuato"))
CodicePromozionale=str(input("Se hai un codice Promozionale: inseriscilo"))

#inizializzo uno sconto per la categoria del cliente
if catCliente=="base":
    sconto=0
elif catCliente=="silver":
    sconto=10
else:
    sconto=20

#aggiorno lo sconto per l'età del cliente
if eta<18 or eta>70:
    sconto=sconto+5

#aggiorno per importo & categoria
if totaleOrdine>200 and catCliente=="gold":
    sconto=sconto+5

#Promo+importo
if CodicePromozionale=="PROMO2025" and totaleOrdine>=100:
    sconto=sconto+10

#check che l'importo sia maggiore di 20 euro
if totaleOrdine<20:
    sconto=0

totaleScontato=(totaleOrdine/100)*sconto
totaleScontato=totaleOrdine-totaleScontato

print("Nome:", nome)
print("Cognome:", cognome)
print("Età:", eta)
print("Categoria cliente:", catCliente)
print("Importo totale dell'ordine:", totaleOrdine)
print("Sconto totale:", sconto, "%")
print("Totale finale da pagare:", totaleScontato)
