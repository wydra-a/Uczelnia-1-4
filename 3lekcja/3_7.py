n = int(input("Liczba studentów:  "))
stop = 0
suma = 0

for i in range(0,n):
    #każdy student musi zaczynać z tym samym stopem
    stop = 0
    while(stop<1):
        w = int(input( "Wynik studenta:  "))
        if(0<=w and w<=100):
            suma = suma + w
            stop = 2
        else:
            print("Niepoprawny wynik")

#poza pętlą, dzieje się tylko raz poza pętlą
print(f"Suma wyników: {suma}")

# WARUNKI
#and - i (spełnione oba)
#or - lub (spełniony jeden)


