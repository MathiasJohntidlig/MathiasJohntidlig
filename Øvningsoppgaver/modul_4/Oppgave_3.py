poeng = int(input("Hvor mange poeng fikk du? "))
# Sjekker om poengene er innenfor gyldig område
if poeng < 0 or poeng > 100:
    print("Ugyldig antall poeng.")
elif poeng >= 90:
    print("A")
elif poeng >= 80:
    print("B")
elif poeng >= 60:
    print("C")
elif poeng >= 50:
    print("D")
elif poeng >= 40:
    print("E")
else:
    print("F")

# --- Forventede testresultater ---
# 95 poeng: A
# 72 poeng: C
# 40 poeng: E
# 12 poeng: F

# --- Steg 4 ---
# Ved å snu rekkefølgen og sjekke E først, vil 95 poeng gi karakteren E.

# --- Steg 5 ---
# Ved å erstatte alle elif med if, vil 95 poeng gi karakterene A, B, C, D og E.

# --- Utvidelse ---
# 150 poeng: Ugyldig antall poeng.
# -10 poeng: Ugyldig antall poeng.

# --- Refleksjon ---
# 1. Da rekkefølgen ble snudd, ga 95 poeng karakteren E fordi Python stopper ved den første sanne betingelsen i en if/elif-kjede.
# 2. Med flere if etter hverandre sjekker Python hver betingelse uavhengig av de andre. Med en if/elif-kjede stopper Python ved den første sanne betingelsen.
# 3. Vi trenger ikke sjekke om poengene er under 90 fordi Python allerede har sjekket dette i den første karakterbetingelsen. Hvis poengene var 90 eller høyere, ville karakteren blitt A.
# 4. Else-delen kjøres når ingen av de foregående betingelsene er sanne. I dette programmet betyr det at gyldige poeng under 40 gir karakteren F.