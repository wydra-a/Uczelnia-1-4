n = int(input("Podaj liczbę:  "))
if(n>=10):
    print("zaliczone")
else:
    print("nie zaliczone")
    print(f"liczba brakujących punktów {10-n}")