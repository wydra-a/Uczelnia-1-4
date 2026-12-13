#Operator + / * - 
print("kalkulator")
x = float(input( "x = "))
operator = str(input( " operator to: "))
y = float(input( "y = " ))

#operator to tekst(str) dlatego musi być w " "
if(operator == "+"):
    print(f"x+y= {x+y}")
if(operator == "-"):
    print(f"x-y= {x-y}")
if(operator == "*"):
    print(f"x*y= {x*y}")

if(operator == "/"):
    if(y==0):
        print("Nie można dzielić przez zero")
    else:
        print(f"x/y= {x/y}")

#{x+y}  -> chcę zapisać wynik jako liczba całkowita 
# to piszę {int(x+y)} 
# #a jeśli do konkretnej liczby to ją biorę w nawias