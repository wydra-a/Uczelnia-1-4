n = int(input("Liczba elementów tablicy:  "))
tablica = []

for i in range(n):
    liczba = int(input("Podaj liczbę:  "))
    tablica.append(liczba) 

#liczba istnieje tylko w pętli for

najwieksza_liczba = tablica[0]
#można mieć mniej, niż zero -> nie zakładaj zera
#można założyć tylko liczby z tablicy

for i in range(0,n):
    if(tablica[i]>najwieksza_liczba):
        najwieksza_liczba = tablica[i]

print(f"Największaliczba: {najwieksza_liczba}")