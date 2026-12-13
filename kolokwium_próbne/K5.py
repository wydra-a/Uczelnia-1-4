n = int(input("podaj liczbe studentów:  "))
l_poprawnych_wyn = 0
poprwne_wyniki = []
stop =0

for i in range(0,n):
    stop = 0
    while(stop<1):
        x = int(input("Podaj wynik studenta:  "))
        if(x>=0 and x<=100):
            l_poprawnych_wyn = l_poprawnych_wyn + 1
            poprwne_wyniki.append(x)
            stop = 2
        else:
            print("Niepoprawny wynik")
            

ile_p = 0
suma_p =0

p = int(input("Wczytaj liczbe przedzial(p):  "))
for i in range(0, len(poprwne_wyniki)):
    if(poprwne_wyniki[i]>p):
        ile_p = ile_p + 1
        suma_p = suma_p + poprwne_wyniki[i]

print(f"Poprawne wyniki: {poprwne_wyniki}")
print(f"ile p: {ile_p}")
print(f"suma p: {suma_p}")




        



        