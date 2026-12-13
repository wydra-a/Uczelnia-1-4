#i - do liczenia ile zmian zostało wprowadzonych
i = 0

#ręka/kieszonka
suma = 0

#stop to dodatkowa zmienna, która pozwala nam zatrzymać pętlę w dowolnym momencie
stop = 0

#aż użytkownik poda zero
while(stop<1):
    liczba = int(input("Podaj kolejną liczbę:  "))
    if(liczba == 0):
           print(f"suma:  {suma}")
           print(f"liczba wprowadzonych wartości:  {i}")
           stop = 2
#aż poda zero

    else:
          suma = suma + liczba
          i = i + 1
          # końcowe zero nie jest liczone więc nie wykonuję się to działąnie przy pętli gdy piszę 0 aby zatrzymać program
