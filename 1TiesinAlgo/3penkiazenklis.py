# 3. Įvedamas penkiaženklis skaičius. Parašyk programą, kuri apskaičiuotų to skaičiaus 1, 2 ir 5 skaitmenų sumą ir likusiųjų skaitmenų sandaugą.
sk = input("Įrašyk penkiaženklį skaičių: ")

sk1 = int(sk[0])
sk2 = int(sk[1])
sk3 = int(sk[2])
sk4 = int(sk[3])
sk5 = int(sk[4])

suma = sk1 + sk2 + sk5
sandauga = sk3 * sk4

print("Suma 1, 2, ir 5 skaičių", suma)
print("Likusių daugyba", sandauga)