# For ciklas
# 2. Keturženklis skaičius turi tokią įdomią savybę: (30 + 25)2 = 3025. Reikia parašyti programą, kuri tikrintų
# ir išvestų visus keturženklius skaičius, pasižyminčius šia savybe, ir suskaičiuotų jų kiekį.

pradzia = 0 # skaitiklis, kad butu galima sekti skaičių

for num in range(1000, 10000): # patikrina visus keturiu skaitmenu skaicius
    x = num // 100  # kad gauti tik pirmus du skaicius
    
    resultatas = (x + 30 + 25) ** 2
    
    # ar rezultatas lygus pradiniam skaiciui
    if resultatas == num:
        print(num)  # parodyk skaicius kuris atitinka salyga
        pradzia += 1  # padidink skaitikli +1

print("Total numbers found:", pradzia) # bendras skaicius, atitinkanciuu savybe
