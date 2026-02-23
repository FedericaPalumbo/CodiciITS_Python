# fare un programma che usando while (true)  e match case
# permette di visualizzare un menu testuale da 1 a 4
# e scrive:
# 1: hai scelto 1
# 2: hai scelto 2
# 3: hai scelto 3
# 4: esci
# gestire anche la scelta non valida

while True:
    # Stampa il menu
    print("\n=== MENU PRINCIPALE ===")
    print("1. Opzione 1")
    print("2. Opzione 2")
    print("3. Opzione 3")
    print("4. Esci")
    
    # Leggi scelta dell'utente
    scelta = int(input("Scegli: "))
    
    # Gestione della scelta con match-case
    match scelta:
        case 1:
            print("Hai scelto l'opzione 1")
        case 2:
            print("Hai scelto l'opzione 2")
        case 3:
            print("Hai scelto l'opzione 3")
        case 4:
            print("Hai scelto Esci")
            break  
        case _: 
            print("Scelta non valida, riprova")