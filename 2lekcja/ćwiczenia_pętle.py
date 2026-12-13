#for(dla) nazwa_zmiennej in range(przedział):
#późneiej to co chcę osiągnąć print(nazwa zmiennej)

for x in range(0,10):
    print(x)

#wypisywanie liter po kolei

#pierwszy sposob
tekst = "przykład"
for t in tekst:
    print(t)

#drugi sposób
for b in "banana":
    print(x)


#wypisywanie rzeczy z listy
#listy wypisujemy w nawiasach kwadratowych []

lista = [1,2,3,4]
for l in lista:
    print(l)

owoce = ["banan", "jabłko", "wiśnia"]
for o in owoce:
    print(o)

#jeśli nie postawię przecinków to napisze mi się ciągiem
#bananjabłkowiśnia


for x in range(0,100):
    if(x%2==0):
        print(x)
        if(x==10):
            break

#for zmienna in [przedział(range) lub odwołanie do konkretnej zmiennej}

 #można przerywać pętle 
 
owocki = ["banan", "jablko", "gruszka"]
for owoc in owocki:
    print(owoc)
    if owoc == "jablko":
        break
# można przerywać warunki za pomocą break

