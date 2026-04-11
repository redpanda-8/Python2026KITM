# IF salygos
# 3. Duoti triju atkarpu ilgiai a, b, c. Parasykite programa, kuri isvestu u ekrana, koki trikampi galima sudaryti is
# duotu atkarpu: lygiasonis, lygiakrastis, statusis, ivairiakrastis. Yra zinoma, kad trikampi galima sudaryti tik tada, 
# kai bet kuriu 2 krastiniu suma yra > už treciaja. Staciojo trikampio krastines tenkina Pitagoro teorema: izambines 
# (ilgiausios krastines) kvadratas yra lygus statiniu (trumpesniu kraštiniu) kvadratu sumai. Jei trikampio sudaryti 
# negalima, i ekrane turi buti isvedamas pranesimas: "Trikampio sudaryti negalima". Pvz:
# Duomenys: 4 4 4 - (rezultatas) trikampis yra lygiakrastis
# Duomenys: 3 4 5 - (rezultatas) trikampis yra statusis
# Duomenys: 6 6 7 - (rezultatas) trikampis yra lygiasonis
# Duomenys: 4 5 6 - (rezultatas) trikampis yra ivairiakrastis
# Duomenys: 1 4 7 - (rezultatas) trikampio sudaryti negalima

a = 4 # krastiniu ilgiai
b = 5
c = 6

if a + b > c and a + c > b and b + c > a: # patikra ar cia isvis trikampis
    if a == b == c: # ar visos krastines lygios
        print("trikampis yra lygiakrastis")
    elif a == b or b == c or a == c: # ar dvi krastines lygios
        print("trikampis yra lygiasonis")
    # ar statusis (Pitagoro teorema)
    elif (a * a + b * b == c * c) or (a * a + c * c == b * b) or (b * b + c * c == a * a):
        print("trikampis yra statusis")
    # ar ivairiakrastis (kreivas sleivas)
    elif (a * a + b * b < c * c) or (a * a + c * c < b * b) or (b * b + c * c < a * a):
        print("trikampis yra ivairiakrastis")
else: # jeigu is viso ne trikampis
    print("trikampio sudaryti negalima")

