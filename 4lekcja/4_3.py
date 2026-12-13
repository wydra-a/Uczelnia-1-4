n = int(input("liczba elementów:   "))
tablica = []
suma = 0
for i in range(n):
    liczba = int(input("Podaj liczbe: "))
    tablica.append(liczba)

for i in range(n):
    suma = suma + tablica[i]

print(f"Średnia  {suma/n}")
print(f"Suma:  {suma}")