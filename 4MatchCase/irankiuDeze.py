# Match-case (Pasirinkimo sakiniai)   ---   LABAI SUDĖTINGAS SKAIČIUOTUVAS - ĮRANKIŲ DĖŽĖ
# 2. Sudėtingesnė užduotis (prijunkite pirmą programą). Prireiks ciklo while ir/arba if. 
# 1. Sukurkite programą "Mini įrankių dėžė", kuri turi meniu su keliais pasirinkimais: 
# 2. Skaičiuotuvas - paprašyti įvesti du skaičius ir veiksmą (+,-,*,/,^,q), kaip ankstesnėje užduotyje. 
# 3. Temperatūros keitiklis - vartotojas įveda skaičių ir pasirenka konvertavimą: C-iš Celsi į Farenh, arba F-iš Farenh į Celsi. 
# 4. Teksto analizė - vartotojas įveda sakinį, o programa suskaičiuoja, kiek jame yra raidžių, skaičių ir tarpų. 
# 5. Išėjimas - baigia darbą. 
# Reikalavimai: 
# 1. Naudoti match-case konstrukciją meniu pasirinkimams įgyvendinti. 
# 2. Į kiekvieną funkcionalumą pereiti pagal vartotojo įvestą pasirinkimą. 
# 3. Jei vartotojas įveda neegzistuojantį pasirinkimą - parodyti klaidos pranešimą. 
# 4. Programa kartojasi tol, kol vartotojas pasirenka "išėjimas"

import math

while True:
    print("\n MINI ĮRANKIŲ DĖŽĖ")
    print("1 - Skaičiuotuvas")
    print("2 - Temperatūros keitiklis")
    print("3 - Teksto analizė")
    print("4 - Išėjimas")

    pasirinkimas = input("Pasirinkite funkciją (1-4): ")

    match pasirinkimas:
        # 1️ - Skaičiuotuvas
        case "1":
            print("\n--- Skaičiuotuvas ---")
            a = float(input("Įveskite pirmą skaičių (a): "))
            b = float(input("Įveskite antrą skaičių (b): "))

            print("\nPasirinkite veiksmą:")
            print("+  - sudėtis")
            print("-  - atimtis")
            print("*  - daugyba")
            print("/  - dalyba")
            print("^  - pirmo skaičiaus kėlimas antruoju laipsniu")
            print("q  - antrojo skaičiaus šaknies traukimas")

            veiksmas = input("Įveskite veiksmą: ")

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
                        rezultatas = math.sqrt(b)
                        print(f"Rezultatas: √{b} = {rezultatas}")
                    else:
                        print("Klaida: iš neigiamo skaičiaus šaknies traukti negalima!")
                case _:
                    print("Tokio veiksmo nėra.")

        # 2️ - Temperatūros keitiklis
        case "2":
            print("\n--- Temperatūros keitiklis ---")
            iskokio = input("Įrašyk iš kokio (C, K, F): ").upper()
            temp = float(input("Įrašyk temperatūrą: "))
            ikoki = input("Įrašyk į kokį konvertuoti (C, K, F): ").upper()

            if iskokio == ikoki:
                rezultatas = temp
            else:
                if iskokio == "C":
                    if ikoki == "F":
                        rezultatas = (temp * 9/5) + 32
                    elif ikoki == "K":
                        rezultatas = temp + 273.15
                elif iskokio == "F":
                    if ikoki == "C":
                        rezultatas = (temp - 32) * 5/9
                    elif ikoki == "K":
                        rezultatas = (temp - 32) * 5/9 + 273.15
                elif iskokio == "K":
                    if ikoki == "C":
                        rezultatas = temp - 273.15
                    elif ikoki == "F":
                        rezultatas = (temp - 273.15) * 9/5 + 32
                else:
                    print("Neteisingai įvesta temperatūros skalė.")
                    continue

            print(f"{temp}°{iskokio} yra {rezultatas:.2f}°{ikoki}")

        # 3️ - Teksto analizė
        case "3":
            print("\n--- Teksto analizė ---")
            tekstas = input("Įveskite sakinį: ")

            raidziu = 0
            skaiciu = 0
            tarpu = 0

            for simbolis in tekstas:
                if simbolis.isalpha():
                    raidziu += 1
                elif simbolis.isdigit():
                    skaiciu += 1
                elif simbolis.isspace():
                    tarpu += 1

            print(f"Raidžių: {raidziu}")
            print(f"Skaičių: {skaiciu}")
            print(f"Tarpų: {tarpu}")

        # 4️ - Išėjimas
        case "4":
            print("\nPrograma baigė darbą")
            break

        # Netinkamas pasirinkimas
        case _:
            print("\n Tokio pasirinkimo nėra. Bandyk dar kartą.")
