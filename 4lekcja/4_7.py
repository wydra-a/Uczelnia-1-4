n = int(input("Podaj liczbę pozycji na tablicy:  "))
tablica = []
liczba_znaleziona = False

for i in range(0,n):
    x = int(input("Podaj liczbę do dodaadnia do tablicy:  "))
    tablica.append(x)

szukana = int(input("Jakiej liczby szukasz:  "))

for i in range(0,n):
    if(tablica[i] == szukana):
        print(f"Znalazłesm liczbę pod indeksem: {i}")
        liczba_znaleziona = True

if(liczba_znaleziona == False):
    print("Nie znaleziono")


