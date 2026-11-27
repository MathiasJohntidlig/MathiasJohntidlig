brus = 24.90
smørbrød = 45
banan = 8.50

# Regner ut totalsummen
totalsum = brus + smørbrød + banan
print("Totalsum:", totalsum)

# Legger til 25 % mva.
print("Totalsum med mva:", totalsum * 1.25)

# Deler regningen på fire personer
print("Pris per person:", totalsum / 4)

# Trekker den billigste varen fra den dyreste
print("Prisforskjell:", smørbrød - banan)
print(type(smørbrød + brus))
print(type(totalsum / 4)) 
# --- Refleksjon ---
# 1. Datatypen ble float fordi jeg la sammen et heltall (int) og et desimaltall (float).
# 2. Datatypen ble float da jeg delte på fire. Jeg ble ikke overrasket, fordi divisjon med / gir et desimaltall i Python.
# 3. Fordelen med variabler er at jeg bare trenger å endre verdien ett sted, i stedet for å endre tall flere steder i koden. Dette gjør koden enklere å vedlikeholde og reduserer risikoen for feil.