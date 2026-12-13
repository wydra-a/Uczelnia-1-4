stop = 0
suma = 0
ile_wartosci = 0

while(stop<1):
    liczba = int(input("Podaj liczbę:  "))
    if(liczba != 0):
        suma = suma + liczba
        ile_wartosci = ile_wartosci +1

    else:
        stop=2

print(f"Suma: {suma}")
print(f"Liczba wprowadzonych wartości: {ile_wartosci}")
