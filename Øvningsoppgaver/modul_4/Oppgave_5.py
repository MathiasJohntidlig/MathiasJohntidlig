riktig_svar = "Oslo"

svar = input("Hva er hovedstaden i Norge? ")

# Feil 1: Brukte = i stedet for ==.
# = brukes til å tildele en verdi.
# == brukes til å sammenligne to verdier.

# Feil 2: Manglet kolon (:) på slutten av if-linjen.
# Opprinnelig kode: if svar = riktig_svar
# Rettet kode:
if svar == riktig_svar:
    print("Riktig!")
else:
    # Feil 3: Manglet innrykk foran print().
    # Koden under else må ha innrykk.
    print("Feil, svaret var", riktig_svar)


# Feil 4: input() returnerer en tekststreng (str).
# Programmet sammenlignet derfor "18" med 18.
# Dette ga False selv om brukeren skrev inn 18.

# Opprinnelig kode:
# alder = input("Hvor gammel er du? ")

# Rettet kode med int() for å konvertere til heltall:
alder = int(input("Hvor gammel er du? "))

if alder == 18:
    print("Du er akkurat myndig!")
else:
    print("Du er ikke 18.")


# --- Refleksjon ---

# 1. Hva var feilene?
# Det ble brukt = i stedet for ==, det manglet kolon
# etter if, det manglet innrykk under else, og alderen
# ble ikke konvertert fra str til int.

# 2. Hvordan oppdaget jeg den logiske feilen?
# Jeg skrev inn 18, men programmet svarte at jeg ikke
# var 18. Python ga ingen feilmelding fordi det er
# tillatt å sammenligne str og int med ==.
# Resultatet ble False fordi verdiene har ulike datatyper.

# 3. Hva er forskjellen på en syntaksfeil og en logisk feil?
# En syntaksfeil hindrer programmet i å kjøre.
# En logisk feil gjør at programmet kjører, men gir feil resultat. Jeg tror logiske feil er farligere fordi de kan være vanskeligere å oppdage.

# 4. Hvilke verdier er det lurt å teste med?
# Riktig hovedstad: Oslo.
# Feil hovedstad: Bergen.
# Alder 17: Du er ikke 18.
# Alder 18: Du er akkurat myndig!
# Alder 19: Du er ikke 18.
# Da tester jeg både riktige og gale svar, samt verdier rett under og over 18.