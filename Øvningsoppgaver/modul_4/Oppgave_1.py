# Ber brukeren skrive inn navn med input() funksjonen, og lagrer det i variabelen navn.
navn = input("Hva heter du?")
print("Hei,", navn)
#print(f"Hei, {navn}!")  # Alternativ måte å skrive ut navnet på ved hjelp av f-string. f-string lar deg sette inn variabler direkte i en tekststreng ved å bruke {}. Dette gjør koden mer lesbar og enklere å skrive.
print(f"Hei, {navn}!" )
alder = input("Hvor gammel er du?")
# print(type(alder)) brukes for å sjekke datatypen til variabelen alder.
print (type(alder))
# alder = int(alder)  # Konverterer alder fra en tekststreng (str) til et heltall (int) ved hjelp av int() funksjonen. Dette er nødvendig for å kunne utføre aritmetiske operasjoner på alder.
alder = int(alder)
# print(type(alder)) skal nå vise at datatypen til alder har endret seg fra str til int etter konverteringen.
print(type(alder))
# print(f"Neste år blir du {alder + 1} år gammel.") brukes for å skrive ut en melding som inkluderer alderen til brukeren neste år. Ved å bruke f-string kan vi sette inn resultatet av uttrykket alder + 1 direkte i tekststrengen.
print(f"Neste år blir du {alder + 1} år gammel.")
# i hoyde = input("Hvor høy er du i meter?") blir brukeren bedt om å skrive inn høyden sin i meter, og verdien lagres som en tekststreng i variabelen hoyde. For å kunne utføre aritmetiske operasjoner på høyden, må den konverteres til et desimaltall (float) ved hjelp av float() funksjonen. Dette gjøres i linjen hoyde = float(hoyde). Til slutt skrives høyden ut i terminalen ved hjelp av print() funksjonen og f-string for å formatere utskriften.
hoyde = input("Hvor høy er du i meter?")
hoyde = float(hoyde)
print(f"Du er {hoyde} meter høy.")
# --- Refleksjon ---
# 1. Python svarte med str før jeg brukte int(). Dette er fordi input() behandler det brukeren skriver inn som tekst, selv om brukeren skriver inn et tall.
# 2. Python ga en TypeError fordi alder var en tekststreng (str), og Python ikke kan legge sammen en tekststreng og et heltall (int).
# 3. Jeg synes f-strengen er enklere å lese fordi variabelen plasseres direkte i teksten. Ved vanlig print med komma legger Python automatisk til mellomrom, mens i en f-streng må jeg selv skrive inn mellomrommene.
# 4. Da jeg skrev tretti i stedet for 30, fikk jeg en ValueError. Dette er fordi int() ikke kan konvertere ordet tretti til et heltall.