# IF konvertuoti temperatūras iš vienos skalės į kitą. Įvedus (1) iš kokio (C/K/F), (2)temperatūrą reikia konvertuoti, 
# ir (3) tipą, į kurį norime konvertuoti = konvertavimas ir išvedamas rezultatas. Skalės įvedamos didžios raidėmis
# ir jei skalė, iš kurios konvert = į kurią konvert sutampa, tuomet konvertuoti nereikia.

iskokio = input("įrašyk iš kokio (C, K, F): ")
temp = float(input("įrašyk temperatūra: "))
ikoki = input("įrašyk į kokį konvert (C, K, F): ")

# ar reik konvertuoti isvis
if iskokio == ikoki:
    rezultatas = temp
else:
    # is Celsiaus
    if iskokio == "C":
        if ikoki == "F":
            rezultatas = (temp * 9/5) + 32
        elif ikoki == "K":
            rezultatas = temp + 273.15

    # is Fahrenheito
    elif iskokio == "F":
        if ikoki == "C":
            rezultatas = (temp - 32) * 5/9
        elif ikoki == "K":
            rezultatas = (temp - 32) * 5/9 + 273.15

    # is Kelvino
    elif iskokio == "K":
        if ikoki == "C":
            rezultatas = temp - 273.15
        elif ikoki == "F":
            rezultatas = (temp - 273.15) * 9/5 + 32

print(f"{temp}°{iskokio} yra {rezultatas:.2f}°{ikoki}")