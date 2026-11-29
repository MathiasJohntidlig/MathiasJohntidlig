# --- Del 1: Forutsi ---

# Snutt 1
# Jeg forventer at "Hei!" blir skrevet ut, men at print(melding) utenfor funksjonen gir en feilmelding.
# Dette er fordi variabelen melding ligger inne i funksjonen.

# def lag_hilsen():
#     melding = "Hei!"
#     print(melding)

# lag_hilsen()
# print(melding)

# Resultat:
# Hei!
# NameError


# Snutt 2
# Jeg forventer at "Jeg bor i Oslo." blir skrevet ut.
# Dette er fordi variabelen by ligger utenfor funksjonen og derfor også kan leses inne i funksjonen.

# by = "Oslo"

# def skriv_by():
#     print(f"Jeg bor i {by}.")

# skriv_by()

# Resultat:
# Jeg bor i Oslo.


# Snutt 3
# Jeg forventer at det blir skrevet ut 10 inne i funksjonen og 5 utenfor funksjonen.
# Dette er fordi endringen av tall skjer lokalt i funksjonen.

# def doble(tall):
#     tall = tall * 2
#     print(f"Inne: {tall}")

# tall = 5
# doble(tall)
# print(f"Ute: {tall}")

# Resultat:
# Inne: 10
# Ute: 5


# --- Del 2: Poengtelleren igjen ---

# Jeg forventer at poeng blir 10 inne i funksjonen, men at print(poeng) skriver ut 0.
# Dette er fordi jeg tenker at endringen skjer lokalt inne i legg_til_poeng(), slik som i snutt 3.

# poeng = 0

# def legg_til_poeng():
#     poeng += 10

# legg_til_poeng()
# print(poeng)

# Resultat:
# UnboundLocalError

# Forventningen min stemte ikke.
# Forskjellen fra snutt 3 er at funksjonen ikke har en parameter som mottar startverdien.
# Python behandler poeng som en lokal variabel, men den har ikke fått noen startverdi.


# --- Eget forsøk ---

# poeng = 0

# def legg_til_poeng(poeng):
#     poeng += 10
#     print(poeng)

# legg_til_poeng(poeng)
# print(poeng)

# Resultat:
# 10
# 0

# Nå fungerer det slik jeg først forventet.
# Parameteren poeng mottar verdien 0.
# Den lokale variabelen blir endret til 10, mens den globale variabelen fortsatt er 0.

# Jeg prøvde også print(poeng += 10), men fikk SyntaxError.
# Jeg lærte at += ikke kan brukes direkte inne i print(), heller ikke med en f-streng.
# Jeg må først endre variabelen og deretter skrive den ut.
# print(poeng + 10) fungerer, men endrer ikke variabelen.
# Jeg trenger heller ikke en f-streng for å skrive ut bare verdien til en variabel.

# --- Løsning A: Med global ---

poeng = 0

def legg_til_poeng():
    global poeng
    poeng += 10

legg_til_poeng()
print(poeng)

# Jeg lærte at global gjør det mulig å endre en variabel som ligger utenfor funksjonen.
# Nå endrer vi den globale variabelen fra 0 til 10, uten å bruke parameter, argument eller return.

# --- Løsning B: Med parameter og return ---

def legg_til_poeng(poeng: int) -> int:
    return poeng + 10

poeng = 0
poeng = legg_til_poeng(poeng)
print(poeng)

# Jeg lærte at jeg kan endre verdien til poeng uten global.
# Jeg sender inn poeng som argument og bruker return
# til å få den nye verdien tilbake.
# Ved å skrive poeng = legg_til_poeng(poeng)
# lagrer jeg den nye verdien i variabelen utenfor funksjonen.


# --- Utvidelse ---

def legg_til_poeng(poeng: int, antall: int) -> int:
    return poeng + antall


def trekk_fra_poeng(poeng: int, antall: int) -> int:
    return poeng - antall


poeng = 0

poeng = legg_til_poeng(poeng, 10)
print(poeng)

poeng = legg_til_poeng(poeng, 25)
print(poeng)

poeng = trekk_fra_poeng(poeng, 5)
print(poeng)

# Jeg har lagt til parameteren antall, slik at jeg selv kan bestemme hvor mange poeng jeg vil legge til eller trekke fra.
# Jeg må nullstille poeng fordi den allerede har verdien 10 fra løsning B.
# Uten nullstilling ville sluttresultatet blitt 40.
# Med nullstilling blir sluttresultatet 30.


# --- Refleksjon ---

# 1. I snutt 1 ble melding opprettet inne i funksjonen.
# Den var lokal og kunne derfor ikke brukes utenfor.
# Dette førte til NameError.
# I snutt 3 sendte vi inn verdien 5 som argument.
# Verdien ble endret til 10 inne i funksjonen, men variabelen utenfor beholdt verdien 5.
# Variablene har samme navn, men forskjellig scope(området i programmet hvor variabelen er tilgjengelig).

# 2. I snutt 2 skulle funksjonen bare lese verdien til by.
# I del 2 prøvde vi å endre verdien til poeng med +=.
# Python behandlet derfor poeng som en lokal variabel, men den hadde ikke fått noen startverdi.
# Dette førte til UnboundLocalError.
# Vi kunne løse dette med global eller parameter og return.

# 3. Jeg ville valgt løsning B med parameter og return.
# Hvis 20 funksjoner kan endre den globale variabelen, blir det vanskelig å finne hvilken funksjon som gjorde feil.
# Med parameter og return er det lettere å følge verdien og se hvor den blir endret.