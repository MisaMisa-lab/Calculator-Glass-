from math import *

def dividi_espressione(espressione):
    pezzi = [] #creo una lista vuota
    numero = "" #contenitore temporaneo per costruire i numeri (inizialmente vuoto)
    operatori = ["+", "-", "*", "/"]
    for carattere in espressione : #legge tutti i caratteri nel espressione
        if carattere.isdigit() or carattere == ".":
            numero += carattere 
        elif carattere in operatori :
            if numero != "": # se il numero non e vuoto
                pezzi.append(numero) #aggiungi questo numero alla lista pezzi
                numero = "" #svuoto il contenitore
            pezzi.append(carattere) #aggiungi l'operatore
        elif carattere == " ":
            continue
        else :
            return None
    if numero != "":
        pezzi.append(numero) #l'ho messo perche alla fine l'ultimo numero non te lo conta perche dopo non ci sta operatore invece cosi l'ultimo lo metti

    return pezzi

def calcola (a, op, b):

    if op == "+" :
        return a + b
    elif op == "-" :
        return a - b
    elif op == "*" :
        return a * b
    elif op == "/" :
        if b == 0 :
            return "Errore: divisione per 0"
        else :
            return a / b
    else :
        print("Operatore non valido!")

def risolvi(pezzi, op_da_risolvere):
    i=0
    while i < len(pezzi) :
        if pezzi[i] in op_da_risolvere :
            risultato = calcola (float(pezzi[i-1]), pezzi[i], float(pezzi[i+1]))
            if risultato is None :
                return None
            pezzi[i-1:i+2] = [str(risultato)]
            i=0
        else :
            i+=1
    return pezzi
    
def risultato_espressione(pezzi) :
    pezzi = risolvi(pezzi, ["*", "/"])
    if pezzi is None :
        return "Errore: divisione per zero"
    pezzi = risolvi(pezzi, ["+", "-"])
    if pezzi is None :
        return "Errore"
    return float(pezzi[0])

espressione = input("Inserisci la tua operazione: ")
pezzi = dividi_espressione(espressione)
if pezzi is None :
    print("Espressione non valida")
else :
    risultato = risultato_espressione(pezzi)
    print("Risultato: ", risultato)
print (pezzi)
