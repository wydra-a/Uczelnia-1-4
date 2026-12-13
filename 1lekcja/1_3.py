# == do porównywania (czy są takie same?)
# !=  Czy są różne?

x = int(input("x = "))
y = float(input("y = "))

# y = float(input()) - opcjonalnie tekst w impucie ale przydatne

# crl + s (zapisywanie)
# kropka - NIEzapisane zmiany
# X - zapisane 

print( "Czy są takie same? ", x == y)
# , - print wie, że ma wypisać dwie różne rzeczy

print( f"Czy są takie same  {x == y}")
# print( f" tekst {liczba/działanie na liczbach} )

print( f"Czy są takie same  {x == int(y)}")
print( f"Czy są takie same  {float(x) == y}")

if(x>y):
    print("True")
else: 
    print("Nie True")

#wcięcia mają znaczenie
# 1)if(komenda):   2)jeśli spełnione   3)else:   4)co jeśłi nie spełnion

