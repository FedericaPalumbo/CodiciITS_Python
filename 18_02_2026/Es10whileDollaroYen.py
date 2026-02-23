"""
fare con il while questo esercizio (fornisco output e non la logica)

Scegli la valuta in cui convertire (dollaro/yen) (Scrivi "esci" per terminare): dollaro
Quanti euro vuoi convertire? 50
50.0 euro corrispondono a 55.0 dollari.

Scegli la valuta in cui convertire (dollaro/yen) (Scrivi "esci" per terminare): yen
Quanti euro vuoi convertire? 10
10.0 euro corrispondono a 1625.0 yen.

Scegli la valuta in cui convertire (dollaro/yen) (Scrivi "esci" per terminare): sterline
Valuta non riconosciuta. Riprova.

Scegli la valuta in cui convertire (dollaro/yen) (Scrivi "esci" per terminare): esci
Grazie per aver usato il convertitore!

"""
while True:
    valuta=str(input("Scegli la valuta in cui convertire (dollaro/yen) (Scrivi 'esci' per terminare):"))

    # controllo validità
    if valuta =="esci":
        print("Grazie per aver usato il convertitore!")
        break   # esce dal ciclo
    if valuta not in ["dollaro", "yen"]:
        print("Valuta non riconosciuta. Riprova.")
        continue
    elif valuta=="dollaro":
        euro=float(input("Quanti euro vuoi inserire?"))
        conversione=euro*1.1
    else:
        euro=float(input("Quanti euro vuoi inserire?"))
        conversione=euro*162.5
    
    print( str(euro) + " euro corrispondono a " + str(conversione) + " " + valuta + ".")


