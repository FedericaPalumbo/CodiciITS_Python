#scelta

AliquotaIvaString=input("iva:")
AliquotaIva =int(AliquotaIvaString)

match AliquotaIva:
    case 0:
        print("articoli medici")
    case 4:
        print("beni prima neccessita")
    case 5:
        print("beni ")
    case 22:
        print("beni di lusso")
    case _:
        print("valore non valido")