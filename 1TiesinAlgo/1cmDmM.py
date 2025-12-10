# 1. Įvedamas dydis cm. Parašyk programą, kuri tą dydį paverstu metrais, decimetrais ir centimetrais.
cm = int(input("įrašyk centimetrus: ..."))

metrai = cm // 100
likocm = cm % 100
decimet = likocm // 10
centimet = likocm % 10

print("metrai:", metrai)
print("decimetrai:", decimet)
print("centimetrai:", centimet)