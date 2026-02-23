a=0
input("Premi tasto per partire")
#100 milioni di cicli

for numero in range(0,100000000,1):
    a+=1
print("finito: a="+str(a))

#python è molto piu lento rispetto a linguaggi come c#
#perché è un linguaggio interpretato: 
#Linguaggi come C# o C++ vengono compilati in bytecode o codice macchina,
# quindi l’esecuzione del ciclo è molto più veloce.
#Python usa un interprete (CPython) che esegue il codice riga per riga,
#e l’operazione di incremento in un ciclo così grande è costosa.
