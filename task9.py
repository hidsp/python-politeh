import math

# ==========================================
# Zadacha 1: Geometriya kruga
# ==========================================
# zaprashivaem radius i srazu perevodim v float
r = float(input("Vvedite radius kruga r: "))

# dlina cherez 2*pi*r, ploshad cherez pi*r^2
circumference = 2 * math.pi * r
# mozhno cherez **, no v zadanii prosili pokazat math.pow
area = math.pi * math.pow(r, 2) 

print(f"Dlina okruzhnosti: {circumference}")
print(f"Ploshad kruga: {area}\n")

# ==========================================
# Zadacha 2: Pryamougolniy treugolnik
# ==========================================
a = float(input("Vvedite katet a: "))
b = float(input("Vvedite katet b: "))

# gipotenuza po teoreme Pifagora cherez koren
c = math.sqrt(a**2 + b**2)
# ugol cherez arctangens (vernet radiany, poetomu srazu konvertiruem v gradusy)
angle_a_rad = math.atan(a / b)
angle_a_deg = math.degrees(angle_a_rad)

print(f"Gipotenuza c: {c}")
print(f"Ugol naprotiv kateta a: {angle_a_deg} gradusov\n")

# ==========================================
# Zadacha 3: Okruglenie vverh i vniz
# ==========================================
num = float(input("Vvedite drobnoe chislo (naprimer 7.3): "))

# floor rubit vniz, ceil okruglyaet vverh
down_val = math.floor(num)
up_val = math.ceil(num)
print(f"Okruglenie vniz: {down_val}, vverh: {up_val}")

# faktorial schitaetsya tolko ot celogo chisla, berem down_val
fact = math.factorial(down_val)
print(f"Faktorial chisla {down_val}: {fact}\n")

# ==========================================
# Zadacha 4: Logarifmy
# ==========================================
x = float(input("Vvedite chislo x bolshe nulya: "))

# schitaem vse tri vida logarifmov
ln_x = math.log(x)           # naturalniy (osnovanie e)
log10_x = math.log10(x)      # desyatichniy (osnovanie 10)
log2_x = math.log(x, 2)      # po osnovaniyu 2

print(f"Naturalniy logarifm: {ln_x}")
print(f"Desyatichniy logarifm: {log10_x}")
print(f"Logarifm po osnovaniyu 2: {log2_x}")