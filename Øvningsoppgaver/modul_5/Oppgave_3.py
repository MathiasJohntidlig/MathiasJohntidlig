def doble_print(tall):
    print(tall * 2)


def doble_return(tall):
    return tall * 2


doble_print(5)
doble_return(5)

a = doble_print(5)
b = doble_return(5)

print(a)
print(b)

print(doble_return(5) + 1)
# print(doble_print(5) + 1) gir TypeError.

print(doble_return(doble_return(3)))


# Utvidelse
def regn_areal(lengde, bredde):
    return lengde * bredde


def skriv_areal(lengde, bredde):
    areal = regn_areal(lengde, bredde)
    print(f"Arealet er {areal}.")


skriv_areal(5, 3)


# --- Refleksjon ---

# 1. doble_return(5) skrev ikke ut noe fordi den bruker return.
# Den regner ut 5 * 2 og gir tilbake verdien 10,
# men jeg må bruke print hvis jeg vil se svaret i terminalen.

# 2. Variabelen a fikk verdien None.
# doble_print(5) skrev ut 10, men ga ikke tilbake tallet 10.
# None betyr at jeg ikke fikk noen verdi tilbake som jeg kunne regne videre med.

# 3. Da jeg la til print("Ferdig!") etter return, ble ikke "Ferdig!" skrevet ut.
# Jeg lærte at return både gir tilbake en verdi og avslutter funksjonen.

# 4. En prosedyre utfører en oppgave, for eksempel å skrive ut noe i terminalen.
# En funksjon gir tilbake en verdi med return.
# Jeg ville brukt en prosedyre hvis jeg bare skulle vise et svar, og en funksjon hvis jeg skulle bruke svaret videre.

# --- Refleksjon på testene ---

# Steg 4:
# Med return kunne jeg regne videre med 10 + 1 og fikk 11.
# Med print fikk jeg TypeError fordi Python prøvde å regne ut None + 1.

# Steg 5:
# Jeg fikk 12 fordi Python startet med det innerste kallet.
# Først ble 3 ganget med 2, som ga 6.
# Deretter ble 6 sendt inn som argument (verdien jeg sender inn) i neste funksjonskall, og 6 * 2 ble 12.


# --- Refleksjon på utvidelsen ---

# regn_areal regner ut 5 * 3 og returnerer verdien 15.
# skriv_areal lagrer verdien 15 i variabelen areal og skriver den ut med en f-streng.
# Her samarbeider en funksjon og en prosedyre.