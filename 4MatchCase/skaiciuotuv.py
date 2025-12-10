# Match-case (Pasirinkimo sakiniai)
# 1. Parašykite programą "Skaičiuotuvas". Reikalavimai: Programa paprašo vartotojo įvesti du skaičius (a ir b). 
# Programa paprašo vartotojo pasirinkti veiksmą:
# + sudėtis. - atimtis. * daugyba. / dalyba. ^ pirmo skaičiaus kėlimas antruoju laipsniu. q antrojo skaičiaus šaknies traukimas. 
# Sprendimą, kokį veiksmą atlikti, realizuokite naudodami pasirinkimo sakinį match-case. 
# Jeigu vartotojas įveda neegzistuojantį veiksmą, programa turi išvesti pranešimą "Tokio veiksmo nėra".

a = float(input("Įveskite pirmą skaičių (a): "))
b = float(input("Įveskite antrą skaičių (b): "))

print("\n Pasirinkite veiksmą:")
print("+  - sudėtis")
print("-  - atimtis")
print("*  - daugyba")
print("/  - dalyba")
print("^  - pirmo skaičiaus kėlimas antruoju laipsniu")
print("q  - antrojo skaičiaus šaknies traukimas")

veiksmas = input("Įveskite veiksmą: ") # renkasi ką darys

match veiksmas:
    case "+":
        rezultatas = a + b
        print(f"Rezultatas: {a} + {b} = {rezultatas}")
    case "-":
        rezultatas = a - b
        print(f"Rezultatas: {a} - {b} = {rezultatas}")
    case "*":
        rezultatas = a * b
        print(f"Rezultatas: {a} * {b} = {rezultatas}")
    case "/":
        if b != 0:
            rezultatas = a / b
            print(f"Rezultatas: {a} / {b} = {rezultatas}")
        else:
            print("Klaida: dalyba iš nulio negalima!")
    case "^":
        rezultatas = a ** b
        print(f"Rezultatas: {a} ^ {b} = {rezultatas}")
    case "q":
        if b >= 0:
            rezultatas = b ** 0.5
            print(f"Rezultatas: √{b} = {rezultatas}")
        else:
            print("Klaida: iš neigiamo skaičiaus šaknies traukti negalima!")
    case _:
        print("Tokio veiksmo nėra.")
