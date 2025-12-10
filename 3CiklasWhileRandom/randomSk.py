# Ciklas While
# Programa prašo įvesti sveiką teigiamą skaičių n (tarkim 100). Programa sugeneruoja atsitiktinį skaičių nuo 1 iki n. 
# Sugeneravus atsitiktinį skaičių vartotojui siūloma atspėti kokį skaičių sugeneravo programa. Įvedus spėjamą skaičių (tarkim 75) 
# programa praneša ar sugeneruotas skaičius didesnis ar mažesnis už įvestą skaičių ir siūlo spėti dar kartą (tarkim "Sugeneruotas 
# skaičius didesnis už 75. Spėk 3 kartą..."). Įvedus didesnius skaičius už n ar neigiamus skaičius programa prašo kartoti įvedimą 
# ir jo neprisumuoja prie spėjimų skaičiaus. Vartotojui atspėjus skaičių - pranešimas, koks buvo sugeneruotas skaičius ir kiek 
# spėjimų buvo atlikta ir kiek buvo bandymų įvesti netinkamą skaičių. Pabaigus žaidimą - siūloma žaisti dar kartą.

import random

print("Sveikas atvykęs į skaičių žaidimą...")

# ciklas kartojasi, jei nori žaisti dar
while True:
    while True:
        try:
            n = int(input("Įvesk teigiamą sveiką skaičių n: ..."))
            if n > 0:
                break
            else:
                print("Skaičius turi būti teigiamas! Bandyk dar kartą.")
        except ValueError:
            print("Įvesk tik sveiką skaičių")

    # random sk nuo 1 iki n
    slaptas = random.randint(1, n)
    # print(f"(DEBUG) Slaptas skaičius: {slaptas}")  # <-- naudinga testavimui
    spėjimai = 0           # kiek teisingų bandymų atlikta
    netinkami_ivedimai = 0 # kiek kartų įvesta netinkama reikšmė
    max_spejimu = 3        # leidžiami tik 3 bandymai

    print(f"\nAš sugeneravau skaičių nuo 1 iki {n}. Spėk koks jis")

    # spėjimo ciklas
    while spėjimai < max_spejimu:
        try:
            spejimas = int(input(f"Spėjimas Nr.{spėjimai + 1}: "))
            # ar įvestas skaičius tinkamas
            if spejimas < 1 or spejimas > n:
                print(f"Skaičius turi būti nuo 1 iki {n}. Bandyk dar kartą")
                netinkami_ivedimai += 1
                continue  # nepridedame prie spėjimų
            
            spėjimai += 1  # tinkamas įvedimas, skaičiuojame spėjimą

            # ar atspėta
            if spejimas == slaptas:
                print(f"Teisingai! Skaičius buvo {slaptas}.")
                print(f"Spėjimų skaičius: {spėjimai}")
                print(f"Neteisingų įvedimų skaičius: {netinkami_ivedimai}\n")
                break
            elif spejimas < slaptas:
                print(f"Skaičius didesnis už {spejimas}. Bandyk dar kartą")
            else:
                print(f"Skaičius mažesnis už {spejimas}. Bandyk dar kartą")

        except ValueError:
            print("Įvesk tik sveiką skaičių")
            netinkami_ivedimai += 1

    # if vartotojas neatspėjo per 3 bandymus
    if spėjimai >= max_spejimu and spejimas != slaptas:
        print(f"\n Bandymų limitas baigėsi! Skaičius buvo {slaptas}.")
        print(f"Neteisingų įvedimų skaičius: {netinkami_ivedimai}\n")

    # ar žaidėjas nori žaisti dar kartą
    kartoti = input("Ar nori žaisti dar? (taip/ne): ... ").lower()
    if kartoti != "taip":
        print("Ačiū, kad žaidei")
        break
