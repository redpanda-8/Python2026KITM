#IF Duoti trys skaičiai, rasti mažiausio ir vidutinio = suma
a = float(input("įrašyk skaičių: "))
b = float(input("įrašyk skaičių: "))
c = float(input("įrašyk skaičių: "))

if a <= b and a <= c:
    maziausias = a
elif b <= a and b <= c:
    maziausias = b
else:
    maziausias = c

vidut = (a + b + c) / 3

suma = maziausias + vidut

print("maziausias:", maziausias)
print("vidutinis:", vidut)
print("maziausio ir vidutinio suma:", suma)
