n = int(input("Podaj liczbę:  "))
stop = 0
poprawne = 0

for i in range(1,n+1):
    print(f"Zgadnij kwadrat liczby {i}")
    stop=0
    while(stop<3):
        w = int(input("Podaj kwadrat liczby:  "))
        if(w == i*i):
            print("dobrze :)")
            stop = 4
            poprawne = poprawne + 1
        else:
            stop = stop + 1
            print("źle :(")

print(f"Liczba poprawnie obliczonych przykładów:  {poprawne}")

