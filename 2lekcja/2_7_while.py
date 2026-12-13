n = int(input( "Wczytaj liczbę nieujemną:  "))

# i zmienna tymczasowa, którą wykorzystuję do chodzenia po pętli
#w while pierw trzeba wymyślić zmienną tymczasową (liczba od której zaczynam)
#w for robię to trakcie pętli

i = 0
while i<n:
    if(i==0):
        print("Python 0")
    if(i>0):
        print(f"Python {2**i}")
    i = i+1
# zwiększanie wartości o jeden i = 1 + 1 dla while !!!
#TRZEBA GO ZATRZYMAĆ 
