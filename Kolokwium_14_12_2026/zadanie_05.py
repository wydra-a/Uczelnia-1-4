n = int(input("Podaj liczbe n(liczba studentow): "))
tablica = []
for i in range(0,n):
    stop = 0
    while(stop<1):
        x = int(input("Wynik studenta: "))
        if(x>=0 and x<=100):
            tablica.append(x)
            stop = 2
        else:
            print("Niepoprawny wynik")
p = int(input("Podaj nowy prog P[0-100]: "))
suma = 0
liczbyOdP = 0
for i in range(0,n):
    if(tablica[i]<p):
        suma = suma + tablica[i]
        liczbyOdP += 1
print(f"wyniki: {tablica}")
print(f"Suma: {suma}")
print(f"Liczby mniejsze od p: {liczbyOdP}")
