# Ciklas While
# 1. Suprogramuokite programinę įrangą kavos aparatui. Pradinė kavos kaina įvedama klaviatūra. Kaina nurodoma eurais 
# (tarkim 2,20). Nurodžius kavos kainą, prašoma mesti monetą. Kavos aparatas priima 10, 20, 50 centų arba 1, 2 eurus 
# (klaviatūra įvedamas skaičius 10 arba 20 arba 50 arba 1 arba 2). Įmetus tinakamą monetą (tarkim 1) parodomas pranešimas, 
# kiek liko sumokėti (tarkim 1,20) ir prašoma mesti monetą dar. Įmetus tinkamą monetą (tarkim 2), kavos aparatas išveda 
# pranešimą: Grąžą (tarkim 80 centų arba tarkim 1,20 euro) ir palinkima "skanios kavos".
# Įmetus netinkamą monetą (tarkim 58), išvedamas pranešimas "Netinkama moneta. Meskite dar kartą". Suskaičiuoti ir išvesti
# pabaigoje, kiek buvo bandymų įmesti "padirbtą" monetą ir kiek kartų buvo metama "tikra" moneta.

kaina = float(input("Iveskite kavos kaina): "))
kiekImestaPinigu = 0  # kiek imesta pinigu is viso
netinkamosMonetos = 0  # netinkamos monetos
tinkamosMonetos = 0  # tinkamos monetos

valid_coins = [10, 20, 50, 1, 2] # kokios gali buti monetos

while kiekImestaPinigu < kaina: # kartoja cikla iki kol pasiekia kavos kaaina
    pinigas = float(input("Imeskite moneta(10, 20, 50 ct, 1 ar 2 eurus): "))
    
    if pinigas in valid_coins: # ar tinka pinigas
        kiekImestaPinigu += pinigas # piniga pridek prie imestu pinigu
        tinkamosMonetos += 1        # piniga pridek prie tinkamu monetu
        likusiSuma = kaina - kiekImestaPinigu # kiek dar reikia imesti
        
        if kiekImestaPinigu >= kaina: # jeigu pasieke kavos kaina - duok grazos
            graza = kiekImestaPinigu - kaina
            print(f"Graza: {graza:.2f} eur") # kad butu du skaiciai po kablelio
            print("Skanios kavos")
        else: # jeigu nepasieke kavos kainos - parodom kiek dar reikia imesti
            print(f"Dar reikia: {likusiSuma:.2f} eur")
    else: # jeigu netinka pinigas - pridek prie netinkamu monetu
        netinkamosMonetos += 1
        print("Netinkama moneta. Meskite dar karta")

print(f"Tinkamos monetos: {tinkamosMonetos}")
print(f"Netinkamos monetos: {netinkamosMonetos}")
