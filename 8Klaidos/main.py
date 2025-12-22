# Klaidų gaudymas: skaitymas iš 10 txt failų, sveikųjų skaičių analizė, klaidų žurnalas
# Duomenys pateikti dešimtyje tekstinių failų. Reikia nuskaityti failuose esančius sveikuosius skaičius, apskaičiuoti jų sumą, kiekį, 
# didžiausią ir mažiausią skaičius ir jų kiekius. Visą informaciją surašyti į bylą rez.txt.  Kad nebūtų viskas taip paprasta ir lengva yra 
# įsimaišę „nekorektiškų“ duomenų ir bylos vardų. Visus nekorektiškus duomenis reikia surašyti į bylą klaidos.txt tokiu formatu:
# Byla duom1.txt 1 eilutė elementas ‘a‘ nėra sveikasis skaičius | Byla duom1.txt 1 eilutė elementas ‘15x‘ nėra sveikasis skaičius
# Byla duom1.txt 5 eilutė elementas ‘Labai‘ nėra sveikasis skaičius | Byla duom1.txt 5 eilutė elementas ‘sunku‘ nėra sveikasis skaičius
# Byla duom4.txt nesurasta
# Perteklinius tarpus ir „enter“ paspaudimus eliminuoti ir nefiksuoti klaidų žurnale.Naudot: failų skaitymą/rašymą, list, tuple, set, str metodus, ciklus, if, try/except

import os

# Aplankas, kuriame yra main.py
DATA_DIR = os.path.dirname(__file__)

# Kokius failus norim rasti
expected_files = []
for i in range(1, 11):
    expected_files.append(f"duom{i}.txt")
# ---------------------------------------------------- Kintamieji rezultatams (sveikiems skaičiams)
sveiki = []  # kaupsime visus rastus sveikuosius skaičius

with open("klaidos.txt", "w", encoding="utf-8") as klaidos_out: # Atidaryti errors žurnalą

    for fname in expected_files: # eit per visus failus
        path = os.path.join(DATA_DIR, fname)

        if not os.path.exists(path): # Jei failo nėra - rašyk į klaidos.txt > continue prie kito
            klaidos_out.write(f"Byla {fname} nesurasta\n")
            continue

        with open(path, "r", encoding="utf-8") as f:
            eil_nr = 0  # Skaityk eilutėmis po vieną eilės nr

            for eilute in f:
                eil_nr += 1  # Didiname eilutės numerį (skaityk kitą)
                eilute = eilute.strip() # NUIMGTI \n ir tarpus iš galų

                if eilute == "": # Jei eilutė tuščia – praleidžiam (klaidos nefiksuojam)
                    continue # Skaityk kitą
                # Padaliname eilutę į elementus (žodžius / skaičius)
                elementai = eilute.split()  # split() automatiškai check daug tarpų
                # Einame per kiekvieną elementą
                for el in elementai:

                    # Jei elementas tuščias (realistiškai split() jo neduos) > praleidžiam
                    if el == "":
                        continue
                    # Bandome paversti į int (sveiką skaičių)
                    try:
                        skaicius = int(el)
                        sveiki.append(skaicius)  # jei pavyko > pridedame
                    except ValueError:
                        # Jei nepavyko – tai nekorektiškas elementas
                        klaidos_out.write(
                            f"Byla {fname} {eil_nr} eilute elementas '{el}' nera sveikasis skaicius\n"
                        )
with open("rez.txt", "w", encoding="utf-8") as rez_out: # Dabar sk rezultatus ir rašyk į rez.txt

    # Jei neradome nė vieno sveiko skaičiaus
    if len(sveiki) == 0:
        rez_out.write("Sveikuju skaiciu nerasta\n")
    else:
        kiekis = len(sveiki) # Kiekis
        suma = 0 # Suma bus
        for x in sveiki:
            suma += x
        # Didžiausias ir mažiausias
        didziausias = max(sveiki)
        maziausias = min(sveiki)

        # Kiek kartų pasikartojo didžiausias ir mažiausias
        kiek_max = sveiki.count(didziausias)
        kiek_min = sveiki.count(maziausias)

        # Rašome viską į rez.txt
        rez_out.write(f"Sveikuju skaiciu kiekis: {kiekis}\n")
        rez_out.write(f"Suma: {suma}\n")
        rez_out.write(f"Didziausias skaicius: {didziausias} (kiekis: {kiek_max})\n")
        rez_out.write(f"Maziausias skaicius: {maziausias} (kiekis: {kiek_min})\n")

print("Atlikta. Sugeneruoti failai: rez.txt ir klaidos.txt")