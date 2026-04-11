# Suprogramuokite seną kinų žaidimą lazdomis. Žaidžia du žaidėjai. Yra 10 lazdelių. Žaidėjai paeiliui ima nuo 1 iki 3 
# lazdų. Pirmas žaidimą pradeda kompiuterio atsitiktiniu būdu sugeneruotas žaidėjas (tai gali būti žaidėjas nr 1 arba 
# žaidėjas nr 2, jei yra suvedami žaidėjų vardai, kompiuteris atsitiktiniu būdu parenka žaidėjo vardą). Žaidimas tęsiasi 
# tol kol nesibaigia lazdelės. Pralaimi tas, kuris paėmė paskutinę lazdelę.
# Suprogramuokite žaidimą taip, kad galėtų žaisti du žmonės. Žaidimo pradžioje yra 10 lazdelių. Kiekviename žaidimo etape 
# atspausdinamas žaidėjo numeris, lazdelių skaičius, ir užklausa - kiek lazdelių paims žaidėjas. Nepamirškite pakeisti 
# žaidėjų eilės numerius ir mažinti lazdelių skaičių. Nepamirškite, pabaigoje išvesti laimėjusio žaidėjo numerio. 
# Nepamirškite, kad žaidėjas negali paimti daugiau nei tris lazdeles (apsaugokite ir nuo 0 ir neigiamų reikšmių), ir 
# taip pat negali paimti lazdelių daugiau nei liko.
# Be žaidimo paslaugos programa sukuria žaidimo "registravimo" failą 02reg.txt, kuriame yra pateikiama informacija apie 
# žaidimo eigą. Pvz:
# Žaidėjų vardai: Algis ir Jonas
# Lazdelių pasirinktas skaičius yra 10
# Žaidimą pradeda Jonas
# Jonas paima 3 lazdeles. Liko 7
# Algis paima 3 lazdeles. Liko 4
# Jonas paima 3 lazdeles. Liko 1
# Algis paima 1 lazdeles. Liko 0
# Žaidimą laimėjo Algis
# Į užklausą "ar žaisite dar?" pasirinko "ne"
# Žaidimą žaidė 1 kartą(us)

import random

def lazdaZaisti(): # zaidimo funk
    zaidejai = []   # zaideju masyvas
    for i in range(2): # i = [0, 1]   2 kartus klaus vardo
        vardas = input(f"įvesk žaidėjo varda {i+1}: ") # {i+1} - kad prasidetu nuo 1, ne nuo 0
        zaidejai.append(vardas) # pridedam varda i zaideju masyva

    pirmasZaidejas = random.choice(zaidejai) 
    print(f"{pirmasZaidejas} pradeda žaisti.")

    lazdeles = 10 # zaidimo pradzia
    dabarZaidziaIndex = zaidejai.index(pirmasZaidejas)
    kiekZaide = 0
    zaidimoReg = []

    while lazdeles > 0: # kol yra lazdeliu:
        kasZaidzia = zaidejai[dabarZaidziaIndex]
        print(f"\n{kasZaidzia} eilė. Liko: {lazdeles}")

        while True:
            try:
                kiekPaima = int(input(f"{kasZaidzia}, kiek imsi lazdelių (1-3)? "))
                if kiekPaima < 1 or kiekPaima > 3:
                    raise ValueError("gali paimti tik 1, 2 arba 3.")
                if kiekPaima > lazdeles:
                    raise ValueError(f"{lazdeles} liko, imk mažiau.")
                break
            except ValueError as klaida:
                print(klaida)

        lazdeles -= kiekPaima # Atimti is visu kiek paimta
        zaidimoReg.append(f"{kasZaidzia} ima {kiekPaima} lazdeles. {lazdeles} liko")

        if lazdeles == 0: # kai lazdeliu nebelieka:
            laimetojas = zaidejai[1 - dabarZaidziaIndex]  # apkeisti vietomis pagal indeksa
            zaidimoReg.append(f"Laimėjo: {laimetojas}")
            print(f"Laimėjo: {laimetojas}")
            break

        dabarZaidziaIndex = 1 - dabarZaidziaIndex # apkeiciam

    with open("02reg.txt", "a", encoding="utf-8") as f: # irasyti i faila
        f.write(f"Žaidėjai: {zaidejai[0]} ir {zaidejai[1]}\n")
        f.write(f"Pradžioje 10 lazdelių\n")
        f.write(f"{pirmasZaidejas} pradeda žaidimą\n")
        for entry in zaidimoReg:
            f.write(entry + '\n')
        f.write(f"Žaidė {kiekZaide + 1} kartu(s)\n\n")

    
    
    # AR DAR NORI ZAISTI
    arDarZaisti = input("Ar dar nori žaisti? (taip/ne): ").lower()
    if arDarZaisti == 'taip':
        lazdaZaisti()
    else:
        print("Bai bai")

        # AR DAR NORI ZAISTI
        # arDarZaisti = input('Ar dar nori žaisti? (taip/ne): ').lower()
        # if arDarZaisti != 'taip': # jeigu nebenori zaisti
        #     print(f'žaidei {kiekZaide} kartu(s)')
        # break

lazdaZaisti()