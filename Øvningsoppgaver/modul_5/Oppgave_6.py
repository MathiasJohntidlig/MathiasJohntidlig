# --- Oppgave 6: Finn feilen 3.0 ---

# Opprinnelig kode:

# def regn_pris(antall, pris_per_stk)
#     total = antall * pris_per_stk

# def skriv_kvittering(navn, total):
# print(f"Kvittering for {navn}")
#     print(f"Totalt: {total} kr")

# def avslutt():
#     print("Takk for handelen!")

# pris = regn_pris(3, 49.90)
# skriv_kvittering("Michael", pris)
# print(f"Du betalte {total} kr.")
# avslutt

# --- Rettet kode ---

def regn_pris(antall, pris_per_stk):
    total = antall * pris_per_stk
    return total

def skriv_kvittering(navn, total):
    print(f"Kvittering for {navn}")
    print(f"Totalt: {total} kr")

def avslutt():
    print("Takk for handelen!")

pris = regn_pris(3, 49.90)
skriv_kvittering("Michael", pris)
print(f"Du betalte {pris} kr.")
avslutt()

# --- Refleksjon ---

# 1. Det manglet kolon etter definisjonen av regn_pris().
# Det manglet innrykk på første print i skriv_kvittering().
# Variabelen total ble brukt utenfor funksjonen.
# Funksjonen regn_pris() manglet return.
# Det manglet parenteser ved kallet på avslutt().

# 2. Manglende return og manglende parenteser ved avslutt ga ingen feilmelding.
# Uten return fikk variabelen pris verdien None i stedet for resultatet av utregningen.
# Uten parenteser ble ikke avslutt() kjørt, og takkemeldingen ble derfor ikke skrevet ut.

# 3. Jeg byttet ut total med pris i f-strengen.
# Variabelen total er lokal inne i regn_pris().
# Den er derfor ikke tilgjengelig utenfor funksjonen.
# Ved å bruke return total kan jeg lagre resultatet i variabelen pris utenfor funksjonen.

# 4. Forsøk med print(avslutt):

# print(avslutt)

# Dette skriver ut informasjon om selve funksjonen, blant annet navnet og en adresse i minnet.
# Uten parenteser refererer jeg bare til funksjonen. Med parenteser kaller jeg funksjonen, slik at koden inne i den blir kjørt.