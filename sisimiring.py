import math
print("Berapa panjang sisi miring segitiga siku siku?")

tegak=float(input("Panjang sisi tegak adalah ="))
datar=float(input("Panjang sisi mendatar adalah ="))

miring=float(math.hypot(tegak, datar))
print(f"Hasil panjang sisi miringnya adalah = {miring}")