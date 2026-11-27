navn = "Michael"
alder = 31

print("Hei, jeg heter", navn)
print("Jeg er", alder, "år gammel")
print("Ha det!")
# --- Refleksjon ---
# 1. Det var fire feil i koden. Michael manglet anførselstegn, print var skrevet som pritn, det manglet anførselstegn etter gammel og en avsluttende parentes på siste linje.
# 2. Den vanskeligste feilen å forstå ut fra feilmeldingen var "unterminated string literal", fordi jeg måtte forstå hva Python mente med en uavsluttet tekststreng.
# 3. Feilmeldingen peker ikke alltid på riktig linje fordi Python kan oppdage feilen senere enn der den faktisk oppstod. For eksempel kan en manglende parentes påvirke hvordan Python tolker de neste linjene.