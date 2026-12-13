x = float(input("Liczba pierwsza:  "))
y = float(input("Liczba druga:  "))
if(x>y):
    print("Liczba pierwsza jest większa od drugiej",  x,">",y)
if(x<y):
    print(f"Liczba druga jest większa od pierwszej  {y}>{x}")
if(x==y):
    print(f"Liczba pierwsza i druga są sobie równe: {y}={x}")