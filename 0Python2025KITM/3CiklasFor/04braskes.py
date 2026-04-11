# For ciklas
# 8. Vasaros pradžioje prasideda braškių sezonas. Pirmąją dieną lysvėje prinoko b braškių. Kiekvieną kitą dieną prinoksta
# d braškių daugiau, negu prieš tai buvusią. Parašykite programą, skaičiuojančią, kiek prinokusių braškių k bus po n dienų.
# Pasitikrinkite: kai b =4, d = 5, n = 3, tuomet kompiuterio ekrane turi būti rodoma: Per 3 dienas prinoko 27 braškės.

b = 4  # pirmos dienos braskes
d = 5  # prinoksta extra braskes kasdien
n = 3  # dienos

braskes = 0 # pradeti skaicuoti nuo 0

for i in range(n): # kiekviena diena prie jau turimu
    braskes += b + (i * d)  # dienai (i) +pridedam naujai prinokusias

print(f"{braskes} braskes prinoko per {n} dienas.")
