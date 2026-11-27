alder = 31
aldersgrense = 18
navn = "Michael"
antall_studenter = 30 

# Jeg tror svaret blir True
print(alder > aldersgrense)

# Jeg tror svaret blir True
print(alder == 31)

# Jeg tror svaret blir True
print(alder != aldersgrense)

# Jeg tror svaret blir False
print(alder <= aldersgrense)

# Jeg tror svaret blir True
print(navn == "Michael")

# Jeg tror svaret blir False
print(navn == "michael")

# Jeg tror svaret blir True
print(antall_studenter >= 30)

# Jeg tror svaret blir True
print(alder + 5 > antall_studenter)
# --- Refleksjon ---

# 1. Uttrykk 5 og 6 gir forskjellige svar fordi Python skiller mellom store og små bokstaver. "Michael" og "michael" regnes derfor som forskjellige tekststrenger.
# 2. Forskjellen er at = brukes til å tilordne en verdi til en variabel, mens == brukes til å sammenligne om to verdier er like.
# 3. Python utfører den aritmetiske operasjonen først (alder + 5), og sammenligner deretter resultatet med antall_studenter.
# 4. True og False er nyttige når et program skal ta avgjørelser basert på betingelser. For eksempel kan et program sjekke om en person er gammel nok til å få tilgang til noe.