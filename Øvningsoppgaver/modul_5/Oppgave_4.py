# --- Del 1: Karakterkalkulatoren ---

# int betyr at vi forventer et heltall.
# -> str betyr at funksjonen skal returnere tekst.

def finn_karakter(poeng: int) -> str:
    if poeng < 0 or poeng > 100:
        return "Ugyldig poengsum"
    elif poeng >= 90:
        return "A"
    elif poeng >= 80:
        return "B"
    elif poeng >= 60:
        return "C"
    elif poeng >= 50:
        return "D"
    elif poeng >= 40:
        return "E"
    else:
        return "F"


# -> None betyr at prosedyren ikke returnerer en resultatverdi.
def skriv_resultat(navn: str, karakter: str) -> None:
    print(f"Hei, {navn}! Du fikk karakteren {karakter}.")


navn = input("Hva heter du? ")
poeng = int(input("Hvor mange poeng fikk du? "))

karakter = finn_karakter(poeng)
skriv_resultat(navn, karakter)


# --- Del 2: Hva typehint ikke gjør ---

def doble(tall: int) -> int:
    return tall * 2


# Jeg forventer 55 fordi "5" er tekst som gjentas to ganger.
print(doble("5"))


# --- Utvidelse: Handlekurven fra modul 3 ---

brus = 24.90
smørbrød = 45
banan = 8.50


# Returnerer summen av de tre prisene.
def regn_total(brus: float, smørbrød: float, banan: float) -> float:
    return brus + smørbrød + banan


# Returnerer totalsummen med 25 prosent mva.
def legg_til_mva(totalsum: float) -> float:
    return totalsum * 1.25


# Returnerer prisen per person.
def del_regning(totalsum: float, antall: int) -> float:
    return totalsum / antall


totalsum = regn_total(brus, smørbrød, banan)
total_med_mva = legg_til_mva(totalsum)
per_person = del_regning(totalsum, 4)

print(f"Totalsum: {totalsum:.2f} kr")
print(f"Totalsum med mva: {total_med_mva:.2f} kr")
print(f"Pris per person: {per_person:.2f} kr")
print(f"Prisforskjell: {smørbrød - banan:.2f} kr")

print(type(smørbrød + brus))
print(type(totalsum / 4))


# --- Refleksjon ---

# 1. Jeg synes den nye karakterkalkulatoren er lettere å lese fordi koden er delt opp i forskjellige oppgaver.
# Funksjonen finner karakteren, mens prosedyren skriver den ut.

# 2. Med 95 poeng får jeg A selv om jeg bytter elif med if.
# Dette er fordi return avslutter funksjonen med en gang.
# Python går derfor ikke videre til de andre betingelsene.
# I modul 4 brukte vi print, som ikke avsluttet koden.

# 3. Typehint forteller hvilke datatyper en funksjon forventer å motta og returnere.
# Python stopper meg ikke når jeg sender inn "5" i stedet for 5.
# Resultatet blir teksten "55" i stedet for tallet 10.
# Typehint gjør det lettere å forstå koden og oppdage feil.


# --- Refleksjon på utvidelsen ---

# Jeg har delt handlekurven inn i tre funksjoner.
# Hver funksjon utfører en utregning og returnerer resultatet.
# Hvis mva-satsen endres, trenger jeg bare å endre 1.25 inne i funksjonen legg_til_mva.