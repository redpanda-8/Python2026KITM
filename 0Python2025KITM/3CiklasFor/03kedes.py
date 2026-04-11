# For ciklas
# 7. Architektas suprojektavo salę, kurioje bus n eilių. Pirmoje eilėje stovės k kėdžių, o kiekvienoje kitoje – 2 kėdėmis 
# daugiau, negu prieš tai buvusioje. Parašykite programą, kuri apskaičiuotų, kiek iš viso kėdžių s reikia užsakyti, kad 
# architekto sumanymas būtų įgyvendintas. Pasitikrinkite. Kai n = 3, o k = 8, turi būti išvesta: Reikia užsakyti s = 30 kėdžių.

n = 3  # kiek eiliu
k = 8  # kedes pirmoje eileje

kiekKedziu = 0 # pradeti skaicuoti nuo 0

# pereik per kiekviena eile ir pridek +2 kedes toje eileje
for i in range(n):
    kiekKedziu += k + (i * 2)

print(f"{kiekKedziu} keddziu reikia uzsakyti.")
