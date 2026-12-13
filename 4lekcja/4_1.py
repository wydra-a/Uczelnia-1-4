#len(nazwa_tablicy) -> liczba elementów
#nazwa_tablicy[numer] -> wartość pod indeksem od POCZĄTKU licząc
#nazwa_tablicy[-numer] -> wartość pod indeksem od KOŃCA licząc
#na początku 0,  od końca -1   -> pierwszy

#nazwa_tablicy = [elemnt1, element2, ...]
#STAWIAĆ PRZECINKI

#TO DORZUCA LICZBĘ NA KONIEC (nic nie zamienia)
# .append() -> dodaj na koniec
#nazwa_tablicy.append(element_dorzucany)
#nie zapomnij o kropce

#ZASTĘPOWANIE ZMIENNEJ
# nazwa_tablicy[numer_elementu] = element_nowy

liczby=[4, 7, 2, 9]
print(len(liczby))
print(f"Pierwszy elemnt:  { liczby[0] } " )
print(f"Ostatni elemnt:  { liczby[-1] } " )
liczby[1] = 10 # podmiana elementu 1 -> czyli 2, na 10
print(liczby)

# wypisanie całej tablicy
# print(nazwa_tablicy)