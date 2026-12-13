n = int(input("Podaj liczbę studentów:  "))
poprawne_wyniki_studentow = []
stop = 0
liczba_studentow_z_wynikiem_min_50 = 0
suma = 0

for i in range(0,n):
    stop = 0
    while(stop<1):
        wynik_studenta = int(input("Podaj wynik studenta:  "))
        if(wynik_studenta>=0 and wynik_studenta<=100):
            poprawne_wyniki_studentow.append(wynik_studenta)
            suma = wynik_studenta + suma
            stop = 2
        else:
            print("Niepoprawny wynik")

for i in range(0,n):
    if(poprawne_wyniki_studentow[i] >=50):
        liczba_studentow_z_wynikiem_min_50 = liczba_studentow_z_wynikiem_min_50 + 1

print(f"Poprawne wyniki stydentów:  {poprawne_wyniki_studentow}")
print(f"Liczba studentów z wynikiem powyżej 50pkt.: {liczba_studentow_z_wynikiem_min_50}")
print(f"Średni wynik studentów: {suma/n}")