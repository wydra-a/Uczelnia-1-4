# Kolokwium

**Czas pracy — 60 minut. Maksymalny wynik — 20 punktów.**

Zakres obejmuje materiał zajęć 2–4 — typy danych, konwersje, warunki, pętle i listy. Każde zadanie zapisz w osobnym pliku pod nazwą podaną w poleceniu. Każda linia wejścia odpowiada jednemu wywołaniu `input()` bez komunikatu w nawiasach. Zachowaj podany format wyjścia. Możesz przyjąć dane zgodne z opisem.

Korzystaj z podstawowego Pythona. Obliczenia wykonuj za pomocą warunków i pętli. Nie używaj bibliotek, funkcji `sum()`, `min()`, `max()`, `sorted()`, metod `count()` i `sort()` ani list składanych. Definiowanie własnych funkcji nie jest wymagane. Zadania są niezależne, a częściowe rozwiązania mogą otrzymać część punktów.

## Zadanie 1. Próg zaliczenia — 2 punkty

Wczytaj nieujemną liczbę całkowitą oznaczającą liczbę punktów. Jeżeli wynik wynosi co najmniej 10, wypisz `Zaliczone`. W przeciwnym przypadku wypisz `Niezaliczone` oraz liczbę brakujących punktów. Użyj `if` i `else`.

Zapisz rozwiązanie w `zadanie_01.py`.

**Przykładowe wejście**

```text
7
```

**Przykładowe wyjście**

```text
Niezaliczone
Brakuje punktów: 3
```

**Punktacja**

- 1 pkt — poprawna decyzja, także dla wyniku dokładnie 10.
- 1 pkt — poprawne obliczenie brakujących punktów i format wyjścia.

## Zadanie 2. Suma liczb podzielnych przez 3 — 3 punkty

Wczytaj dodatnią liczbę całkowitą `n`. Za pomocą pętli przejdź przez liczby od 1 do `n` włącznie i oblicz sumę tych, które są podzielne przez 3. Wypisz tylko wynik. Jeżeli nie ma takich liczb, wynik wynosi 0.

Zapisz rozwiązanie w `zadanie_02.py`.

**Przykładowe wejście**

```text
10
```

**Przykładowe wyjście**

```text
18
```

**Punktacja**

- 1 pkt — poprawny zakres pętli.
- 1 pkt — wybór liczb podzielnych przez 3.
- 1 pkt — poprawna suma i wynik również dla `n < 3`.

## Zadanie 3. Wczytywanie do zera — 4 punkty

Wczytuj liczby całkowite za pomocą `while`, aż użytkownik poda 0. Wypisz sumę i liczbę wprowadzonych wartości. Końcowe zero nie jest liczone. Liczby ujemne są dozwolone. Jeżeli pierwszą wartością jest zero, oba wyniki wynoszą 0.

Zapisz rozwiązanie w `zadanie_03.py`.

**Przykładowe wejście**

```text
5
-2
7
0
```

**Przykładowe wyjście**

```text
Suma: 10
Liczba wartości: 3
```

**Punktacja**

- 1 pkt — odczyt danych pętlą `while` i zakończenie na zerze.
- 1 pkt — poprawna suma.
- 1 pkt — poprawna liczba wartości bez końcowego zera.
- 1 pkt — obsługa zera jako pierwszej wartości i format wyjścia.

## Zadanie 4. Największa wartość i jej indeks — 5 punktów

Wczytaj dodatnią liczbę całkowitą `n`, następnie `n` liczb całkowitych i zapisz je na liście. Za pomocą pętli i warunków znajdź największą wartość oraz indeks jej pierwszego wystąpienia. Indeksy numeruj od zera. Jeśli szukana wartość występuje kilka razy, wypisz najmniejszy z odpowiadających jej indeksów.

Początkową szukaną wartość pobierz z pierwszego elementu listy. Nie używaj metod `index()` ani `count()` ani funkcji `min()` i `max()`. Zapisz rozwiązanie w `zadanie_04.py`.

**Przykładowe wejście**

```text
5
3
8
-2
8
1
```

**Przykładowe wyjście**

```text
Największa: 8
Indeks: 1
```

**Punktacja**

- 1 pkt — poprawne wczytanie listy.
- 1 pkt — inicjalizacja szukanej wartości pierwszym elementem i poprawne przejście przez listę.
- 1 pkt — znalezienie poprawnej wartości, również dla liczb ujemnych.
- 1 pkt — indeks pierwszego wystąpienia, również przy powtórzeniach.
- 1 pkt — poprawny format i obsługa listy z jednym elementem.

## Zadanie 5. Wyniki powyżej progu — 6 punktów

Wczytaj dodatnią liczbę studentów `n`. Następnie dla każdego studenta wczytaj wynik całkowity od 0 do 100 włącznie. Jeżeli wynik jest poza zakresem, wypisz `Niepoprawny wynik` i ponawiaj odczyt dla tego samego studenta. Użyj pętli `for` z wewnętrzną pętlą `while`. Poprawne wyniki zapisuj na liście.

Po zebraniu wyników wczytaj całkowity próg `p` z zakresu 0–100. Przejdź przez listę i policz wyniki ściśle większe od `p` oraz ich sumę. Wypisz listę wszystkich poprawnych wyników i oba obliczone wyniki. Jeśli żaden wynik nie przekracza progu, licznik i suma wynoszą 0.

Zapisz rozwiązanie w `zadanie_05.py`.

**Przykładowe wejście**

```text
3
80
-5
50
60
50
```

**Przykładowe wyjście**

```text
Niepoprawny wynik
Wyniki: [80, 50, 60]
Powyżej progu: 2
Suma powyżej progu: 140
```

**Punktacja**

- 1 pkt — obsługa kolejnych studentów przez `for`.
- 2 pkt — ponawianie błędnego odczytu przez `while`, poprawne granice 0 i 100, komunikat.
- 1 pkt — zapis dokładnie `n` poprawnych wyników na liście i wczytanie progu.
- 1 pkt — poprawne zliczenie wyników ściśle większych od progu.
- 1 pkt — suma, format wyjścia i obsługa braku wyników powyżej progu.

## Oddanie pracy

Umieść pliki w folderze `kolokwium`, dodaj folder do swojego repozytorium na GitHubie i wyślij prowadzącemu link do tego folderu. W przypadku prywatnego repozytorium zapewnij prowadzącemu dostęp.
