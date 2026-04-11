# Ciklas While
# Įvedamas bet koks skaičius. Parašykite programą, kuri tą skaičių pavaizduotų žvaigždutėmis pradedant vienetais.
# Įvedami duomenys: 254 
# Rezultatas:
# ****
# *****
# **
# Įvedami duomenys: 123321
# Rezultatas:
# *
# **
# ***
# ***
# **
# *

skaicius = input("Iveskite skaiciu: ") # skaičius kaip stringas, kad lengviau pasiekti po viena

for digit in reversed(skaicius): # ziurim nuo skaiciu galo
    kiekZvaigzduciu = int(digit) # keiciam i int'a
    print('*' * kiekZvaigzduciu) # dauginam is skaiciaus kiek bus zvaigzduciu
