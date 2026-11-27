poeng = 0
# Jeg tror poeng blir: 10
poeng = poeng + 10
print(poeng)

# Jeg tror poeng blir: 35
poeng += 25
print(poeng)

# Jeg tror poeng blir: 30
poeng -= 5
print(poeng)

# Jeg tror poeng blir: 60
poeng *= 2
print(poeng)

# Jeg tror poeng blir: 15.0
poeng /= 4
print(poeng)
# --- Refleksjon ---
# 1. Alle forutsigelsene mine stemte med resultatene i terminalen.
# 2. Datatypen gikk fra int til float i det siste steget, fordi divisjon med / gir et desimaltall i Python.
# 3. Utvidelsen ga samme resultat som +=. Fordelen med += er at det er en kortere skrivemåte som både utfører utregningen og oppdaterer verdien til variabelen. Uten = ville ikke resultatet blitt lagret, og neste utregning ville ikke bygget videre på den nye verdien.