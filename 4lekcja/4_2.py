x = int(input("liczba pozycji w tablicy:   "))

tablica = []
if(x>0):
    for i in range(0,x): #w tym przedziale
        p = int(input("podaj liczbę:  "))
        tablica.append(p)
    #print(tablica)
    for element in tablica: #chcę wypisać każdy element(zmienna jak i) z tablicy
        print(element)

#ZA KAZDY ELEMENT W TABLICY WYDRUKUJ ELEMENT
#    for element in tablica:
#         print(element)
