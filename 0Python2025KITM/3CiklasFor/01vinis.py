# For ciklas
# 1. Vienu smūgiu stalius įkala vinį į k cm gylį. Parašykite programą, kuri išspausdintu plaktuko dūžį "Tuk!"
# su kiekvienu smūgiu, šalia smūgio numerį ir kiek vinies ilgio dar liko neįkaltos. Kalamos vinies ilgis n cm. 
# Baigus kalti vinį, pranešama "Vinis įkalta".

n = 15  # vinies ilgis cm
k = 4   # kiek cm ikala vienu kartu

smugiai = n // k  # kiek smugiu bus

for i in range(1, smugiai + 1): # pradek rodyti nuo 1(ne nuo 0) ir su nauja uzklausa padidink +1
    kiekLikoVinies = n - (i * k)  # atimam kiek dar liko po smugio
    if kiekLikoVinies > 0: # jeigu dar liko kalti
        print(f"Tuk! Smugio nr: {i}. kiek liko ilgio: {kiekLikoVinies} cm")
    else: # jeigu nebeliko - uzdarom for loop'a
        print(f"Tuk! Smugio nr: {i}. Vinis ikalta")

# kai nebelieka (kiek liko dar kalti) ilgio
if n % k != 0: # ar yra liekana - jeigu yra - kartoti ikalimaa dar karta
    kiekLikoVinies = n - (smugiai * k)  # ar liko ilgio
    print(f"Tuk! Smugio nr: {smugiai + 1}. Vinis ikalta.")
