stop = 0
suma = 0
liczbaLiczb = 0
while(stop<1):
    n = int(input("Podaj liczbe(-1): "))
    if(n==-1):
        break
    else:
        liczbaLiczb += 1
        suma = suma + n
print(f"Liczba wpisanych liczb: {liczbaLiczb}")
print(f"Suma tych liczb: {suma}")