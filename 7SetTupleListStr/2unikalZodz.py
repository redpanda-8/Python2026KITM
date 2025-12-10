# 2. Unikalių žodžių analizė tekste - Naudojame: skaitymą iš failo, str metodus, list, set, list.count()
# Duotas tekstinis failas tekstas.txt.
# Užduotys:
# 1. Perskaitykite failą.
# 2. Išskaidykite tekstą į žodžius (split).
# 3. Paverskite visus žodžius mažosiomis raidėmis.
# 4. Pašalinkite visus nereikalingus simbolius (‚ „“.!?-)
# 5. Sudarykite set iš žodžių — taip rasite unikalių žodžių rinkinį.
# 6. Atspausdinkite:
# - kiek skirtingų žodžių yra tekste;
# - 20 dažniausiai pasikartojančių žodžių (dict naudoti negalime). Naudokite:
# - du list: vieną žodžiams, vieną — pasikartojimų kiekiams; ARBA (ir) list.count() metodą.

# Atidarome tekstas.txt failą skaitymui
with open("tekstas.txt", "r", encoding="utf-8") as f:
    tekstas = f.read()   # perskaitome visą failo turinį į vieną didelį string kintamąjį
tekstas = tekstas.lower() # lower() - viską paverčia mažosiomis
nereikalingi_simboliai = ".,!?-„“‚\";:()[]{}" # ko nereiks

for simb in nereikalingi_simboliai: # juos pakeičiame tarpu
    tekstas = tekstas.replace(simb, " ")
zodziai = tekstas.split()  # split() be argumentų - skaidys pagal tarpus - gauname LIST, pvz. ["labas", "rytas", "labas", "miestas", ...]

if len(zodziai) == 0: # jeigu failas tuščias - ar n4ra dalybos iš nulio ar klaidų
    print("Faile nėra žodžių.")
else:
    unik_zodz_rinknys = set(zodziai)  # set automatiškai pašalina pasikartojimus
    # KIEK skirtingų žodžių yra txt
    kiek_skirtingu = len(unik_zodz_rinknys)
    print(f"Skirtingų žodžių kiekis tekste: {kiek_skirtingu}")
    # 20 DAŽNIAUSIAI pasikartit žodžių _____  DU LIST + count())
    # 2 LIST: 1 - bus žodžiai __ 2 - kiek kartų jie pasikartojo
    zodziu_sarasas = []       # visi unikalūs žodžiai
    pasikartojimu_sarasas = []  # jų pasikartojimų skaičiai

    for zodis in unik_zodz_rinknys:
        zodziu_sarasas.append(zodis)
        pasikartojimu_sarasas.append(zodziai.count(zodis)) # KIEK kartų žodis pasirodo pradiniame zodziai sąraše

    # DBR turim du paralelinius sąrašus: ___ zodziu_sarasas[i] - žodis ___ pasikartojimu_sarasas[i] - kiek kartų jis pasikartojo
    # Norime rasti 20 dažniausių žodžių.
    #  - kiekvieną kart rasti didžiausią reikšmę pasikartojimu_sarasas + print tą žodį ir skaičių
    #  - delete tą žodį iš sąrašo, kad kitą kartą rasti kitą
    TOP_KIEKIS = 20 # parodyti max 20

    print("\nDažniausiai pasikartojantys žodžiai:")

    kiek_rodyti = min(TOP_KIEKIS, len(zodziu_sarasas)) # jeigu unikalių žodžių mažiau nei 20, paimk tiek, kiek yra

    for _ in range(kiek_rodyti):
        max_pasikartojimu = max(pasikartojimu_sarasas)  # randame didžiausią pasikartojimų SKAIČIUS
        indeksas = pasikartojimu_sarasas.index(max_pasikartojimu) # randame JO INDEX

        # pagal tą indeksą paimti žodį
        dazniausias_zodis = zodziu_sarasas[indeksas]
        print(f"{dazniausias_zodis} - {max_pasikartojimu} kartų")  # atspausdiname rezultatą

        # pašaliname šį žodį ir jo pasikartojimų kiekį iš sąrašų,
        # kad kitame cikle rastume kitą dažniausią žodį
        del zodziu_sarasas[indeksas]
        del pasikartojimu_sarasas[indeksas]