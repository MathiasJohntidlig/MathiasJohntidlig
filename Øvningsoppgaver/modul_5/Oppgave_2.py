def hilsen(navn, alder, by="Oslo"):
    print(f"Hei, {navn}! Du er {alder} år og bor i {by}.")

hilsen("Michael", 31)
hilsen("Michael", 31, "Kristiansand")
hilsen(alder=31, navn="Michael")

# hilsen(31, "Michael") gir feil rekkefølge i utskriften.
# hilsen("Michael") gir TypeError fordi alder mangler.
# Standardverdien by="Oslo" kan ikke stå først.

# --- Refleksjon ---

# 1. Parametere er variablene i definisjonen av prosedyren.
# Argumenter er verdiene vi sender inn når vi kaller den. Navn er en parameter, mens "Michael" er et argument.

# 2. Jeg fikk ingen feilmelding, men utskriften ble feil.
# Python fordeler argumentene etter rekkefølgen på parameterne. Derfor fikk navn verdien 31, og alder fikk verdien "Michael".

# 3. Ja, det fungerte selv om variablene hadde forskjellige navn.
# Argumentet (det jeg sender inn) er brukerens_navn.
# Parameteren (det som tar imot verdien) er navn.
# Begge får verdien "Michael", og utskriften blir "Hei, Michael!".
# De trenger altså ikke å hete det samme for at det skal fungere.

# 4. Det fungerte fordi jeg brukte navngitte argumenter.
# Argumenter (verdiene jeg sender inn) er 31 og "Michael".
# Parametere (variablene som tar imot verdiene) er alder og navn.
# Ved å skrive alder=31 og navn="Michael" forteller jeg Python hvor verdiene skal, selv om rekkefølgen er snudd.
# Dette er nyttig når jeg skal sende inn mange verdier, fordi jeg slipper å huske hvilken rekkefølge de skal stå i.
# Det gjør det også lettere å forstå hva verdiene betyr i koden.

# --- Refleksjon på utvidelsen ---

# Når jeg ikke oppgir en by, bruker Python automatisk Oslo.
# Når jeg oppgir Kristiansand, brukes Kristiansand i stedet.
# Oslo er standardverdien (verdien som brukes hvis jeg ikke sender inn en annen verdi).

# Da jeg endret definisjonen til:
# def hilsen(by="Oslo", navn, alder): fikk jeg SyntaxError (syntaksfeil).
# Dette er fordi parametere med standardverdi må stå etter parametere uten standardverdi, altså navn og alder.
# Rekkefølgen i print har ingenting med denne feilen å gjøre.