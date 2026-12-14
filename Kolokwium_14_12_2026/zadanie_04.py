n = int(input("Podaj liczbe n(dlugosc tablicy): "))
tablica = []

for i in range(0,n):
    x = int(input("Podaj nową liczbę do tablicy: "))
    tablica.append(x)
najmniejsza = tablica[0]
indeks = 0
for i in range(0,n):
    if(tablica[i]<najmniejsza):
        najmniejsza = tablica[i]
        indeks = i
print(f"tablica: {tablica}")
print(f"najmniejsza wartosc: {najmniejsza}")
print(f"indeks pierwszego wystapienia: {indeks}")
