# IF Mokytoja vertina mokinių diktantus. Mokinys,
# padaręs <=2 klaidas gauna įvertinimą "Gerai",
# padaręs 3-7 klaidas - "patenkinamai",
# >7 klaidas - "nepatenkinamai".
# Parašykite programą, kuri, įvedus mokinio padarytų klaidų skaičių nustatytų, kokį įvertinimą reikia parašyti mokiniui.
klaidos = int(input("įrašyk kiek klaidų: "))

if klaidos <= 2:
    įvertinimas = "Gerai"
elif klaidos <= 7:
    įvertinimas = "Patenkinamai"
else:
    įvertinimas = "Nepatenkinamai"

print("Įvertinimas: ", įvertinimas)
