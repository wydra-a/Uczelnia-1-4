n = int(input("Podaj liczbe n: "))
suma = 0
for i in range(1,n+1):
    if(i%2==1):
        suma = suma + i

print(f"Suma nieparzystych: {suma}")
