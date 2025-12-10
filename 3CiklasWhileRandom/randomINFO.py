# random yra standartinė Python biblioteka, kuri naudojama atsitiktinių  skaičių
#  generavimui ir atsitiktinių pasirinkimų darymui iš sekų (pvz., sąrašų).

#Kaip ją importuoti :)?
import random 

#1. Atsitiktinis skaičius nuo 0.0 iki 1.0
ats = random.random()
print(ats)

#2. Atsitiktinis sveikas skaičius
atsInt = random.randint(1, 10) #Grąžina sveiką skaičių tarp a ir b (įskaitant abu rėžius).
print(atsInt)

#3. Atsitiktinis skaičius su žingsniu
# random.randrange(start, stop, step) step nėra privalomas 
atsIntStep = (random.randrange(0, 10, 2)) # 0, 2, 4, 6 arba 8 (10 nepaimamas :), nes range veikia 'iki')
print(atsIntStep)

#4. Atsitiktinis elementas iš sąrašo
# random.choice(sequence)
vaisiai = ['obuolys', 'bananas', 'kriausė', 'apelsinas', 'mandarinas', 'persimonas']
kaSiandienValgom = random.choice(vaisiai)
print(kaSiandienValgom)

#5. Atsitiktinis elementų maišymas
# random.shuffle(sequence)
kortos = ['Valetas', 'Dama', 'Karalius', 'Tūzas']
random.shuffle(kortos)
print(kortos)


# 6. Atsitiktinis kelių elementų pasirinkimas
# random.sample(population, k). 
# Grąžina naują sąrašą su k atsitiktinių elementų iš duotos sekos (be pasikartojimų).
skaiciai = list(range(1, 50)) # sugeneruojamas sąrašas nuo 1 iki 49 [1, 2, 3, ... 48, 49]
teleLoto = random.sample(skaiciai, 6)  # pasirenkame atsituiktinius 6 skaicius 
print(teleLoto)

# 7. Atsitiktinis realus skaičius iš intervalo
# random.uniform(a, b)
atsFloat = random.uniform(1.5, 7.5)
print(atsFloat)