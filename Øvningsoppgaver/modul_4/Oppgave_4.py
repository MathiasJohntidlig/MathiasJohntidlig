# --- Del 1 - Forutsi ---

# alder = 25
# er_student = True
# har_medlemskort = False

# Jeg tror svaret blir False
# print(alder < 12 or alder > 67)

# Jeg tror svaret blir True
# print(er_student and alder < 30)

# Jeg tror svaret blir True
# print(not har_medlemskort)

# Jeg tror svaret blir False
# print(er_student and har_medlemskort)

# Jeg tror svaret blir True
# print(er_student or har_medlemskort)

# Jeg tror svaret blir True
# print(not er_student or alder < 30)


# --- Del 2 - Billettluka ---

alder = int(input("Hvor gammel er du? "))
er_student = input("Er du student? (ja/nei) ").lower() == "ja"

if alder < 12 or alder > 67:
    pris = 0
elif er_student and alder < 30:
    pris = 50
else:
    pris = 120

print(f"Billettprisen er {pris} kr.")

if not er_student:
    print("Tips: Studenter under 30 får rabatt.")


# --- Forventede testresultater ---
# 8 år, ikke student: 0 kr
# 70 år, ikke student: 0 kr
# 22 år, student: 50 kr
# 35 år, student: 120 kr
# 25 år, ikke student: 120 kr

# --- Utvidelse ---
# Uten .lower() vil Ja gi False fordi Python skiller mellom store og små bokstaver.
# .lower() gjør alle bokstavene små, slik at både Ja og ja fungerer.


# --- Refleksjon ---
# 1. and krever at begge betingelsene er sanne, mens or krever at minst én av betingelsene er sann.
# 2. En student på 35 år må betale 120 kr fordi studenten ikke oppfyller kravet om å være under 30 år.
# 3. not snur en boolsk verdi, slik at True blir False og False blir True. Jeg kunne også skrevet if er_student == False: for å få samme resultat.
# 4. En student på 70 år får gratis inngang fordi alderen er over 67. Rekkefølgen mellom disse to betingelsene spiller ingen rolle her, fordi en person ikke kan være både over 67 og under 30 år.