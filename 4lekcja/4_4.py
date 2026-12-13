n = int(input("Podaj ile pozycji ma mieć tablica:  "))
tablica_wszystkie_liczby = []

for i in range(n):
    liczba = int(input("Podaj liczbę:  "))
    tablica_wszystkie_liczby.append(liczba) 

tablica_wieksze_od_zera = []
#i -> iteracja(numer powtórzenia pętli) 
for i in range(n):
    if(tablica_wszystkie_liczby[i]>0):
        tablica_wieksze_od_zera.append(tablica_wszystkie_liczby[i])

print(f"Tablica z elementami większymi od zera:  {tablica_wieksze_od_zera}")
print(f"Liczba elementów tablicy(wieksze od zera):  {len(tablica_wieksze_od_zera)}")