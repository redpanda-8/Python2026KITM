# 2. Duoti du masyvai A(n) ir B(m). Sudaryti masyvą C(x) kuris gaunamas iš masyvo A teigiamų ir masyvo B neigiamų elementų
# A+    B-
# A array
ivestis_A = input("Įveskite A masyvą: ")
A_str = ivestis_A.split()
A = []

for s in A_str:
    A.append(int(s))

# B array
ivestis_B = input("Įveskite B masyvą: ")
B_str = ivestis_B.split()
B = []

for s in B_str:
    B.append(int(s))

C = []  # galutinis masyvas

# Tik teigiami iš A
for x in A:
    if x > 0:
        C.append(x)
# Tik neigiami iš B
for y in B:
    if y < 0:
        C.append(y)

print("C masyvas:", C)