aldersgrense = 18
alder = int(input("Hvor gammel er du? "))

if alder >= aldersgrense:
    print(f"Du er {alder} år, og gammel nok.")
else:
    print(f"Du er {alder} år, og ikke gammel nok.")

print("Takk for at du sjekket!")

# --- Forventede testresultater ---
# 17 år: Ikke gammel nok.
# 18 år: Gammel nok.
# 19 år: Gammel nok.
# 15 år: Ikke gammel nok.
# 25 år: Gammel nok.

# --- Utvidelse ---
# Ved bruk av > i stedet for >= vil en person på 18 år ikke regnes som gammel nok.

# --- Refleksjon ---
# 1. Da jeg fjernet innrykket, fikk jeg en IndentationError. Innrykket forteller Python hvilke linjer som tilhører if- eller else-blokken. Da jeg fjernet kolonet, fikk jeg en SyntaxError fordi kolonet markerer at det kommer en kodeblokk.
# 2. Linjen skrives ut uansett hvilken alder brukeren skriver inn, fordi den ikke tilhører verken if- eller else-blokken. 
# 3. Uttrykket gir en boolsk verdi, enten True eller False. Hvis betingelsen er True, kjøres koden under if. Hvis betingelsen er False, kjøres koden under else.
# 4. >= er riktig fordi en person som er akkurat 18 år også skal regnes som gammel nok. Det er en lett feil å gjøre fordi operatorene ligner på hverandre, men forskjellen er om likhet inkluderes eller ikke.