riktig_brukernavn = "michael"
riktig_passord = "python123"

# Henter inn brukernavn og passord.
brukernavn = input("Skriv inn brukernavn: ")
passord = input("Skriv inn passord: ")

# Utvidelse: Henter inn alder og konverterer til int.
alder = int(input("Hvor gammel er du? "))

# Sjekker om både brukernavn og passord er riktig.
# and krever at begge betingelsene er True.
if brukernavn == riktig_brukernavn and passord == riktig_passord:

    # Utvidelse: Brukeren må være minst 13 år.
    if alder < 13:
        print("Du er for ung til å logge inn.")
    else:
        print(f"Velkommen, {brukernavn}!")

# Hvis bare brukernavnet er riktig.
elif brukernavn == riktig_brukernavn:
    print("Feil passord.")

# Hvis brukernavnet er feil.
else:
    print("Ukjent bruker.")


# --- Forventede testresultater ---

# Test 1: Riktig brukernavn og riktig passord, michael, python123, 25 år.
# Forventet: Velkommen, michael!

# Test 2: Riktig brukernavn og feil passord, michael, python456, 25 år.
# Forventet: Feil passord.

# Test 3: Feil brukernavn og riktig passord, ola, python123, 25 år.
# Forventet: Ukjent bruker.

# Test 4: Feil brukernavn og feil passord, ola, python456, 25 år.
# Forventet: Ukjent bruker.


# --- Testing av utvidelsen ---

# michael, python123, 12 år, Forventet: Du er for ung til å logge inn.

# michael, python123, 13 år, Forventet: Velkommen, michael!


# --- Refleksjon ---

# 1. Hvordan løste jeg oppgaven?
# Jeg brukte and for å sjekke om både brukernavn og passord var riktig. Begge må være True.
# Jeg kunne også brukt en if inni en annen if.

# 2. Hvorfor er rekkefølgen viktig?
# Jeg må sjekke både brukernavn og passord først.
# Hvis jeg sjekker bare brukernavnet først, vil programmet kunne skrive Feil passord selv om
# passordet er riktig. Python stopper ved den første sanne betingelsen i if/elif/else-kjeden.

# 3. Hvorfor sier ekte nettsider ofte bare
# "Feil brukernavn eller passord"?
# Det handler om sikkerhet. Da får ikke en person som prøver å bryte seg inn, vite om brukernavnet faktisk eksisterer.

# 4. Hvorfor teste alle fire kombinasjonene?
# For å kontrollere at programmet fungerer i alle situasjoner, ikke bare når alt er riktig.
# Det gjør det lettere å oppdage logiske feil.