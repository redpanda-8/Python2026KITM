# 3. Stalo futbolo turnyro rezultatai - Naudojame: skaitymas iš failo, list, tuple, set, split, count
# Failas rezultatai.txt, struktūra: Žaidėjas1 Žaidėjas2 Rezultatas
# Pvz.: Jonas Petras 3:1, Asta Rūta 2:2, Petras Jonas 0:1, Asta Jonas 1:3
# Užduotys:
# 1. Nuskaitykite failą ir sudarykite list of tuples:
# (zaidejas1, zaidejas2, ivarciai1, ivarciai2).
# 2. Suraskite ir atspausdinkite faile ataskaita.txt:
# - visus unikalias žaidėjus (set),
# - kiek rungtynių kiekvienas žaidėjas žaidė (naudoti count + filtravimą). Laikysime, kad vienas įrašas yra 
# vienos rungtinės,
# - kuris žaidėjas laimėjo daugiausia rungtynių,
# - kuris žaidėjas pelnė daugiausia įvarčių.
# 3. Sudarykite naują failą suvestineZaid.txt, kuriame:
# - kiekvienas žaidėjas ir jo sužaistų rungtynių skaičius

# 1. NUSKAITOME FAILĄ IR SUDAROME list of tuples (zaidejas1, zaidejas2, ivarciai1, ivarciai2)
rungtynes = []  # čia saugosime visas rungtynes kaip tuple
with open("rezultatai.txt", "r", encoding="utf-8") as f:
    for eilute in f: # einame per KIEKVIENĄ failo eilutę, f yra "failo objektas", kurį galima iteruoti
        eilute = eilute.strip()  # .strip() pašalina tarpus ir \n iš pradžios + galo
        if eilute == "":
            continue  # skip tuščias eilutes

        dalys = eilute.split()  # išskaidome eilutę pagal tarpus
        zaidejas1 = dalys[0] # pirmas masyvo elementas (indeksas 0) yra pirmojo žaidėjo vardas
        zaidejas2 = dalys[1] # antras elementas (indeksas 1) yra antrojo žaidėjo vardas
        rezultatas = dalys[2] # "3:1" išskaidome į du skaičius - trečias elementas dalys sąraše yra rezultatas

        iv_dalys = rezultatas.split(":")  # išskaidome rezultatą pagal dvitaškį: "3:1" → ["3", "1"]
        ivarciai1 = int(iv_dalys[0])  # pirmas elementas (indeksas 0) yra pirmo žaidėjo įvarčių skaičius — paverčiam į int
        ivarciai2 = int(iv_dalys[1])  # Antras elementas (indeksas 1) yra antro žaidėjo įvarčių skaičius — paverčiam į int

        # tuple su vienomis rungtynėmis
        rung = (zaidejas1, zaidejas2, ivarciai1, ivarciai2)
        rungtynes.append(rung)

if len(rungtynes) == 0: # jei nėra jokių rungtynių - galima baigti
    print("Faile nėra rungtynių duomenų.")
else:
    visi_zaidejai = [] # Sudarome LIST SET su visais žaidėjų vardais (dublikatai leidžiami)
    for zaidejas1, zaidejas2, iv1, iv2 in rungtynes:
        visi_zaidejai.append(zaidejas1)
        visi_zaidejai.append(zaidejas2)

    unikalus_zaidejai = set(visi_zaidejai) # Unikalūs žaidėjai (set pašalina pasikartojimus)

    zaidejai_sarasas = [] # zaidejai_sarasas[i] - žaidėjo vardas
    rungtyniu_skaicius = [] # rungtyniu_skaicius[i] - kiek rungtynių sužaidė

    for zaidejas in sorted(unikalus_zaidejai):
        # Kiekvienas žaidėjas yra tiek kartų, kiek kartų jis pasirodo visi_zaidejai sąraše
        kiek = visi_zaidejai.count(zaidejas)
        zaidejai_sarasas.append(zaidejas)
        rungtyniu_skaicius.append(kiek)

    # Laimėjimus kaupsime atskirame sąraše:
    # laimejimu_skaicius[i] atitiks zaidejai_sarasas[i]
    laimejimu_skaicius = []
    for zaidejas in zaidejai_sarasas:
        laimejo = 0
        # Einame per visas rungtynes ir tikriname rezultatus
        for z1, z2, iv1, iv2 in rungtynes:
            # Jei žaidėjas1 ir įmušė >
            if zaidejas == z1 and iv1 > iv2:
                laimejo += 1
            # Jei žaidėjas2 ir įmušė >
            if zaidejas == z2 and iv2 > iv1:
                laimejo += 1
        laimejimu_skaicius.append(laimejo)

    # randame MAX laimėjimų skaičių - laimėjo daugiausia rungtynių
    max_laim = max(laimejimu_skaicius)

    # randame visus žaidėjus, kurie turi tiek laimėjimų
    daugiausiai_laim = [] # kuriame tuščią sąrašą, kuriame laikysime visus žaidėjus, kurie turi daugiausia laimėjimų (jei keli turi vienodai – visi bus įtraukti)
    for i in range(len(zaidejai_sarasas)): # einame per visus žaidėjus pagal jų indeksus
        if laimejimu_skaicius[i] == max_laim: # ar šio žaidėjo laimėjimų skaičius = maksimaliai reikšme
            daugiausiai_laim.append(zaidejai_sarasas[i]) # if Y + žaidėjo vardą į daugiausiai_laim sąrašą

    # ivarciu_skaicius[i] atitinka zaidejai_sarasas[i] - pelnė daugiausia įvarčių
    ivarciu_skaicius = []
    for zaidejas in zaidejai_sarasas:
        ivarciai = 0
        for z1, z2, iv1, iv2 in rungtynes:
            if zaidejas == z1:
                ivarciai += iv1  # prie žaidėjo pridedame įvarčius kaip žaidėjas1
            if zaidejas == z2:
                ivarciai += iv2  # kaip žaidėjas2
        ivarciu_skaicius.append(ivarciai)

    max_ivarciai = max(ivarciu_skaicius)

    daugiausiai_ivarciu = [] # kuriame tuščią sąrašą, kuriame saugosime žaidėjus, kurie pelnė daugiausia įvarčių (gali būti keli su vienodais rezultatais)
    for i in range(len(zaidejai_sarasas)): # per visus žaidėjus pagal index
        if ivarciu_skaicius[i] == max_ivarciai: # ar šio žaidėjo įvarčių skaičius = maksimaliai reikšmei
            daugiausiai_ivarciu.append(zaidejai_sarasas[i]) # if Y + žaidėjo vardą į daugiausiai_ivarciu
    # ATASKAITA suvestineZaid.txt
    with open("ataskaita.txt", "w", encoding="utf-8") as out:
        out.write("Unikalūs žaidėjai:\n")
        for zaidejas in sorted(unikalus_zaidejai):
            out.write(f"{zaidejas}\n")

        out.write("\nRungtynių skaičius kiekvienam žaidėjui:\n")
        for i in range(len(zaidejai_sarasas)):
            out.write(f"{zaidejai_sarasas[i]} - {rungtyniu_skaicius[i]} rungtynės\n")

        out.write("\nŽaidėjas(-ai), laimėję daugiausia rungtynių:\n")
        out.write(f"Maks. laimėjimų skaičius: {max_laim}\n")
        for z in daugiausiai_laim:
            out.write(f"{z}\n")

        out.write("\nŽaidėjas(-ai), pelnę daugiausia įvarčių:\n")
        out.write(f"Maks. įvarčių skaičius: {max_ivarciai}\n")
        for z in daugiausiai_ivarciu:
            out.write(f"{z}\n")

    # suvestineZaid.txt - kiekvienas žaidėjas ir jo sužaistų rungtynių skaičius)
    with open("suvestineZaid.txt", "w", encoding="utf-8") as out2:
        for i in range(len(zaidejai_sarasas)):
            out2.write(f"{zaidejai_sarasas[i]} {rungtyniu_skaicius[i]}\n")
    # print info
    print("Atlikta! Sugeneruoti failai: ataskaita.txt ir suvestineZaid.txt")