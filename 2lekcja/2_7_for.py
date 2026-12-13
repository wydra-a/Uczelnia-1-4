n = int(input( "Wczytaj liczbę nieujemną:  "))
for i in range(0,n):
    if(i==0):
        print("Python 0")
    if(i>0):
        print(f"Python {2**i}")

#i^2 to i**2
#zmienia się "i" nie "n"
# i zmienna tymczasowa, którą wykorzystuję do chodzenia po pętli