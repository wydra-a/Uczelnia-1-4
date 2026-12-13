n = int(input("Podaj liczbę pozycji w liście:  "))

tablica = []


for i in range(0,n):
    liczba = int(input("Podaj liczbę:  "))
    tablica.append(liczba)

najwieksza = tablica[0]
najwieksza_indeks = 0

for i in range(0,n):
    if(najwieksza<tablica[i]):
        najwieksza = tablica[i]
        najwieksza_indeks = i   #zapis na indeks

print(f"Największa:  {najwieksza}")
print(f"indeks największej:  {najwieksza_indeks}")