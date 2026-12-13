n = int(input( "Podaj liczbę;  "))
suma = 0

for i in range (1, n+1):
    if(i%3==0): #MUSI BYĆ I BO N SIĘ NIGDY NIE ZMIENIA
        suma = suma + i

print(f"Suma: {suma}")