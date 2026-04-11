# For ciklas
# 9. Paskutinis knygos puslapis pažymėtas skaičiumi 710. Kiek reikia skaitmenų knygos puslapiams 
# sunumeruoti (numeracija pradedama nuo vieneto)?

paskutinisPsl = 710
skaitmenys = 0

skaitmenys += min(paskutinisPsl, 9) * 1  # skaitmenyss nuo 1 iki 9 puslapių (1 skaitmens)

if paskutinisPsl >= 10: # skaitmenyss nuo 10 iki 99 puslapių (2 skaitmenu skaitmenys)
    skaitmenys += (min(paskutinisPsl, 99) - 9) * 2 

if paskutinisPsl >= 100: # skaitmenys nuo 100 iki paskutinisPsl (3 skaitmenu skaitmenys)
    skaitmenys += (paskutinisPsl - 99) * 3

print(f"{skaitmenys} skaitmenys reikalingi knygos puslapiams sunumeruoti")
