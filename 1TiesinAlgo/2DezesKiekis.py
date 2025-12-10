# 2. Sandėlyje yra p prekių. Visas šias prekes reikia sukrauti į dviejų dydžių dėžes. Į didesnes dėžes telpa d prekių, o į mažesnes - m prekių.
# Parašyk programą, kuri apskaičiuotų, kiek reikės didelių ir mažų dėžių, prekių atitinkamai į jas tilps, ir kiek liks nesupakuota.
P = int(input("Kiek iš viso: "))
D = int(input("Kiek telpa didelėj: "))
M = int(input("Kiek telpa mažoj: "))

did_dez = P // D
kiek_didelej = did_dez * D
likutis = P - kiek_didelej

maz_dez = likutis // M
kiek_mazoj = maz_dez * M
nebetilpo_niekur = likutis - kiek_mazoj

print(f"{kiek_didelej} prekiu {did_dez} didelėse dėžėse.")
print(f"{kiek_mazoj} prekiu {maz_dez} mažose dėžėse.")
print(f"{nebetilpo_niekur} lieka nesupakuota po pakavimo.")