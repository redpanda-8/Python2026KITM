# IF salygos
# 2. Bandeles. Julius, grizes is mokyklos namo, rado mamos rasteli: Nueik i parduotuve ir nupirk bandeliu su varske.
# Jei viena bandele kainuos ne daugiau kaip a eur, nupirk n1 bandeliu. Jei > nei a, bet < nei b, nupirk 
# n2 bandeliu. O jei kainuos b ar > negu b - nupirk n3 bandeliu.
# Nuejes i parduotuve Julius pamate, kad bandele kainuoja k eur.
# Parasykite programa, kuri apskaiciuotu kiek pinigu uz bandeles sumokes Julius. (a visada < nei b).
# Pvz, ekrane ivedus tokius duomenis, turetu buti isvedami tokie rezultatai:
# kaina a = 1,50; kaina b = 1,70
# kiekis n1 = 3; kiekis n2 = 2; kiekis n3 = 1
# bandeles kaina = 1,30

a = 1.50  # kaina a
b = 1.70  # kaina b
n1 = 3    # kiek band pirkti jei kaina <= a
n2 = 2    # kiek band pirkti jei a < kaina < b
n3 = 1    # kiek band pirkti jei kaina >= b
k = 1.30  # vienos bandeles kaina

if k <= a:
    kiek_bandeliu = n1
elif a < k < b:
    kiek_bandeliu = n2
else:
    kiek_bandeliu = n3

galutineKaina = kiek_bandeliu * k

print(f"Julius mokes {galutineKaina} euru uz{kiek_bandeliu} bandeliu(/-es).")
