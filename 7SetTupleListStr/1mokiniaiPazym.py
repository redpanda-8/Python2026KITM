# 1. Mokiniai - Set, tuple, list, str, skaitymas iš failo.
# Duotas tekstinis failas pazymiai.txt.
# Užduotis:
# 1. Perskaitykite visą failą, kiekvieną eilutę paverskite tuple: (vardas, pavarde, pazymys).
# Jonas Jonaitis 8, Asta Petrauskaitė 10, Marius Mariumaitis 7
# 2. Visus tuple sudėkite į list.
# 3. Raskite ir surašykite mokiniaiRez.txt failą:
# - aukščiausią pažymį gavusius mokinius (vardus ir pavardes) (suraskite, koks didžiausias įvertinimas, 
# tarkim 9 ir surašykite visus, kurie gavo 9. Funkcijas min() ir max() galite naudoti)
# - suskaičiuoti kiek mokinių turi aukščiausią įvertinimą;
# - žemiausią pažymį gavusius mokinius (vardus ir pavardes) (suraskite, koks mažiausias įvertinimas, 
# tarkim 4 ir surašykite visus, kurie gavo 4. Funkcijas min() ir max() galite naudoti);
# - suskaičiuoti kiek mokinių turi žemiausią įvertinimą;
# - Atspausdinkite bendrą visų mokinių vidurkį.
# 4. Į failą mokiniuPav.txt atspausdinkite unikalias (nepasikartojančias) pavardes ir šalia skaičių, kiek kartų ji 
# kartojosi (naudoti set).

# 1. Read pazymiai.txt IR SUKURIAME TUPLE sąrašą 
mokiniai = []  # bus TUPLE list, kuriame bus visi mokiniai (vardas, pavarde, pazymys)

with open("pazymiai.txt", "r", encoding="utf-8") as f:
    for eilute in f: # einame per KIEKVIENĄ failo eilutę, f yra "failo objektas", kurį galima iteruoti
        eilute = eilute.strip() # delete \n ir tarpus iš galų (str metodas)
        if eilute == "":        # skip tuščias eilutes
            continue 

        # iš eilutės "Vardas Pavardė pažymys" pasidarome dalis
        dalys = eilute.split() # padaliname eilutę per tarpus - gauname LIST, pvz. ["Jonas", "Jonaitis", "8"]
        vardas = dalys[0] # LIST gautas iš eilute.split() paima pirma index elementa -  pirmas žodis eilutėje
        pavarde = dalys[1] # antras žodis eilutėje
        pazymys = int(dalys[2]) # pažymys turi būti int, ne str - trečias elementas - paverčiam į int
        mokinys = (vardas, pavarde, pazymys) # tuple su trim reikšmėm - sukuriame tuple su mokinio duomenimis

        mokiniai.append(mokinys) # tuple ĮDĖTI į list 

# 2. DIDŽIAUS IR MAŽIAUS PAŽYMYS ____________________________________________________________________________________
pazymiai = [] # atskiras LIST tik pažymiams skaičiavimui
for mokinys in mokiniai:
    pazymiai.append(mokinys[2])   # 2 indeksas – pažymys tuple'e
# kad surasti max ir min 
auksciausias = max(pazymiai)
zemiausias = min(pazymiai)

# 3. SUDAROME SĄRAŠUS SU GERIAUSIAIS IR BLOGIAUSIAIS MOKINIAIS _______________________________________________________
auksciausi_mokiniai = [] # su aukščiausiu pažymiu
zemiausi_mokiniai = [] # su žemiausiu pažymiu

for mokinys in mokiniai: # visus tuple elementus unpacking - išskaido į atskirus 3 kintamuosius
    vardas, pavarde, pazymys = mokinys
    if pazymys == auksciausias: # ar pažymys sutampa su didžiausiu
        auksciausi_mokiniai.append(mokinys)
    if pazymys == zemiausias:  # ar pažymys sutampa su mažiausiu
        zemiausi_mokiniai.append(mokinys)

# 4. APSKAIČIUOJAME BENDRĄ VIDURKĮ ___________________________________________________________________________________
visu_suma = 0
for paz in pazymiai:
    visu_suma += paz
vidurkis = visu_suma / len(pazymiai) # vid = suma / kiekis

# 5. REZULTATUS RAŠOME Į FAILĄ mokiniaiRez.txt ________________________________________________________________________
with open("mokiniaiRez.txt", "w", encoding="utf-8") as out:
    out.write(f"Aukščiausias pažymys: {auksciausias}\n")
    out.write("Mokiniai su aukščiausiu pažymiu:\n")
    for vardas, pavarde, pazymys in auksciausi_mokiniai:
        out.write(f"{vardas} {pavarde}\n")
    out.write(f"Iš viso: {len(auksciausi_mokiniai)} mokiniai\n\n")

    out.write(f"Žemiausias pažymys: {zemiausias}\n")
    out.write("Mokiniai su žemiausiu pažymiu:\n")
    for vardas, pavarde, pazymys in zemiausi_mokiniai:
        out.write(f"{vardas} {pavarde}\n")
    out.write(f"Iš viso: {len(zemiausi_mokiniai)} mokiniai\n\n")
    # Bendras visų mokinių vidurkis
    out.write(f"Bendras visų mokinių vidurkis: {vidurkis:.2f}\n")

# 6. UNIKALIOS PAVARDĖS IR KIEK KARTŲ PASIKARTOJO _______________________________________________________________________

# iš visų mokinių pasiimame tik pavardes ir sudedame į set (unikalios)
unikalios_pavardes = set()   # set – unik element7 rinkinys be pasikartojimų
for mokinys in mokiniai:
    pavarde = mokinys[1] # pavardė yra tuple elemente [1]
    unikalios_pavardes.add(pavarde) # dedame į set (pasikartojimų nebus)

# rašome į failą mokiniuPav.txt - pavardes su jų pasikartojimų skaičiumi
with open("mokiniuPav.txt", "w", encoding="utf-8") as out_pav:
    # per kiekvieną unikalią pavardę suskaičiuojame, kiek kartų ji yra sąraše
    for pavarde in sorted(unikalios_pavardes):   # sorted() – kad būtų abėcėlės tvarka
        kiek = 0
        for mokinys in mokiniai: # kiek kartų pavardė pasirodo sąraše
            if mokinys[1] == pavarde:
                kiek += 1
        out_pav.write(f"{pavarde} {kiek}\n")

# Terminale atspausdinti vidurkį:
print(f"Bendras vidurkis: {vidurkis:.2f}")