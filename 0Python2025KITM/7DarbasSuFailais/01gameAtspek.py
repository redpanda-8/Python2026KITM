# Žaidimas nr 1:
# Suvedam sveiką teigiamą skaičių n (tarkim 100). Programa sugeneruoja atsitiktinį skaičių nuo 1 iki n. Sugeneravus 
# atsitiktinį skaičių vartotojui siūloma atspėti kokį skaičių sugeneravo programa. Įvedus spėjamą skaičių (tarkim 75) 
# programa praneša ar sugeneruotas skaičius didesnis ar mažesnis už įvestą skaičių ir siūlo spėti dar kartą (tarkim 
# 'Sugeneruotas skaičius didesnis už 75. Atliksite 3 spėjimą...'). Įvedus bet kokius simbolius ar neigiamus skaičius 
# programa prašo kartoti įvedimą ir jo neprisumuoja prie spėjimų skaičiaus. Vartotojui atspėjus skaičių rodomas 
# pranešimas, koks buvo sugeneruotas skaičius ir kiek spėjimų buvo atlikta. Pabaigus žaidimą - siūloma sužaisti dar 
# kartą. Žaidimo programavime panaudoti funkcijas.

# Be žaidimo paslaugos programa sukuria žaidimo "registravimo" failą reg.txt, kuriame yra pateikta informacija apie 
# žaidimo eigą. Pavyzdys:
# Vartotojas įvedė skaičių 100.
# Sugeneruotas atsitiktinis skaičius    56.
# 1 spėjimu vartotojas įvedė 85. Atsakymas - sugeneruotas skaičius mažesnis
# 2 spėjimu vartotojas įvedė 50. Atsakymas - sugeneruotas skaičius didesnis
# 3 spėjimu vartotojas įvedė 59. Atsakymas - sugeneruotas skaičius mažesnis
# Į užklausą 'Ar žaisite dar' pasirinko 'Taip' | Vartotojas įvedė skaičių 50. | Sugeneruotas atsitiktinis skaičius 26.


import random

def detales(user_nr, sugeneruotasSk, spejimai, kiekZaista): # paduoti parametrai
    with open('01reg.txt', 'a', encoding='utf-8') as f:       # a(ppendina)papildo reg.txt failo gale
        f.write(f'vartotojas įvedė {user_nr}.\n')
        f.write(f'sugeneruotas numeris: {sugeneruotasSk}.\n')
        
        for i in range(len(spejimai)): # for loopo pradzia
            spejimas = spejimai[i] # i=0, guesses[i]=(guesses[0])=pirmas elemen | i=1, guesses[i]=(guesses[1])=antras elemen
            f.write(f'šiuo {i+1} spėjimu vartotojas įvedė {spejimas}.\n') # {i+1} kad pradetu nuo 1 skaiciuoti(ne 0)
            if spejimas < sugeneruotasSk:
                f.write('sugeneruotas skaičius didesnis.')
            elif spejimas > sugeneruotasSk:
                f.write('sugeneruotas skaičius mažesnis.')
            else:
                f.write('atspėjai!')

        f.write(f'vartotojas atspėjo {len(spejimai)} spėjime.\n')
        f.write(f'vartotojas pasirinko {'taip' if kiekZaista > 0 else 'ne'} -Ar dar nori žaisti?".\n')
        f.write('\n')

def atspek():
    kiekZaista = 0
    while True: # pakartoja zaidima, jei vartotojas pasirenka zaisti dar kartą
        while True: # tikrina ar vartot iveda gerai - ar sveikas sk ir teigiamas
            try:
                n = int(input('įvesk teigiamą skaičių: '))
                if n <= 0:
                    raise ValueError # https://docs.python.org/3/tutorial/errors.html
                break
            except ValueError:
                print('įvesk teigiamą skaičių: ')

        sugeneruotasSk = random.randint(1, n) # sugeneruoja belekoki nuo 1 iki n
        print(f'sugeneruotas atsitiktinis skaičius nuo 1 iki {n}.')

        spejimai = [] # vartotojo ivestu spejimu masyvas
        while True:
            spejimas = input(f'atspėk skaičiu tarp 1 ir {n}: ')
            
            if not spejimas.isdigit() or int(spejimas) <= 0: # Jeigu NEgerai ivede(ar ne raide ir ar ne minusinis)
                print('įvesk teigiamą skaičių: ')
                continue # pakartok tikrinima

            spejimas = int(spejimas) # spejimas -> konvertuojam i sk (int'a) nes input'e ivestas yra stringas
            spejimai.append(spejimas) # prideti spejima prie kitu spejimu

            if spejimas < sugeneruotasSk: # REIKSMIU PALYGINIMAS
                print(f'sugeneruotas skaičius didesnis už {spejimas}.')
            elif spejimas > sugeneruotasSk:
                print(f'sugeneruotas skaičius mažesnis už {spejimas}.')
            else:
                print(f'atspėjai! Taip ir buvo: {sugeneruotasSk}.')
                break
        
        kiekZaista += 1 # prideti per viena
        detales(n, sugeneruotasSk, spejimai, kiekZaista)

        # AR DAR NORI ZAISTI
        arDarZaisti = input('Ar dar nori žaisti? (taip/ne): ').lower()
        if arDarZaisti != 'taip': # jeigu nebenori zaisti
            print(f'žaidei {kiekZaista} kartu(s)')
            break
atspek()