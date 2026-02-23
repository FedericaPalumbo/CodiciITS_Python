#ciclo while che va da 1 a 10
print("ciclo while che va da 1 a 10")
Contatore=1
while Contatore <= 10:
    print('Contatore:', Contatore)
    Contatore +=1  #uguale a contatore++
print("finito")

#Ctrl+C blocca ciclo while infinito
#voi fate ciclo while che va da 10 a 1
# Ciclo while che va da 10 a 1


print("\nCiclo while che va da 10 a 1")

contatore = 10
while contatore >= 1:
    print("Contatore:", contatore)
    contatore -= 1   # diminuisco di 1
print("Finito ciclo da 10 a 1")


# Richiesta voto valido tra 0 e 10
#per obbligare l'utente ad inserire un numero compreso fra 0 e 10 
#utilizzo il break in un ciclo infinito
while True:

    votostring = input("Digita un voto tra 0 e 10: ")
    voto = int(votostring)

    # controllo validità
    if voto >= 0 and voto <= 10:
        print("Numero inserito valido")
        break   # esce dal ciclo
    else:
        print("Numero non valido, riprova")