# 1. Parašykite programą, kuri apskaičiuotų masyvo teigiamų nelyginių elementų, nelygių nuliui, sandaugą.
# Masyvas
ivestis = input("Įveskite masyvo elementus (su tarpais): ")
skaiciai_str = ivestis.split()  # gaunamas sąrašas string
skaiciai = []  # bus int

# Kiekvieną elementą į int
for s in skaiciai_str:
    skaiciai.append(int(s))

sandauga = 1
radau = False  # ar bent vienas tinkamas int

for x in skaiciai:
    if x > 0 and x % 2 != 0:  # teigiamas ir nelyginis
        sandauga *= x
        radau = True

if radau:
    print("Sandauga:", sandauga)
else:
    print("Nėra teigiamų nelyginių elementų!")