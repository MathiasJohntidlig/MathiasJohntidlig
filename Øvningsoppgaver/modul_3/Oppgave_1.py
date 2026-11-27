navn = "Mathias"
# "" brukes til å definere en streng, som er en sekvens av tegn. I dette tilfellet brukes det til å lagre navnet "Mathias" i variabelen navn. 
alder = 30
# int trenger ikke brukes for å definere et heltall, som er et tall uten desimaler. I dette tilfellet blir 30 lagret i variabelen alder.
hoyde = 1.83
# float brukes til å definere et desimaltall, men det er ikke nødvendig å bruke float for å definere et desimaltall. I dette tilfellet blir 1.83 lagret i variabelen hoyde.
er_student = True 
# _ brukes til å definere en boolsk verdi, som kan være enten True eller False. I dette tilfellet blir True lagret i variabelen er_student. 
hobbyer = ["Gaming", "Film", "Serie"] 
# [] brukes til å definere en liste, som er en samling av elementer. I dette tilfellet blir listen ["gaming", "film", "serie"] lagret i variabelen hobbyer med tekstverdier. 
# variabler navn, alder, hoyde, er_ student og hobbyer brukes til å lagre informasjon om Mathias. Navn er en streng, alder er et heltall, hoyde er en float, er_student er en boolsk verdi og hobbyer er en liste med strenger. 

print("Hobbyer:", hobbyer)
print("Er student:", er_student)
print("Høyde:", hoyde)
print("Alder:", alder)
print("Navn:", navn)

# print() funksjonen brukes til å skrive ut informasjonen som er lagret i variablene. : brukes for å formatere utskriften så den blir lettere å lese. 
# "Navn:", brukes til å skrive ut teksten Navn istedenfor å skrive ut variabelen navn direkte. Dette gjør det mer lesbart for brukeren. 
# Jeg velger å skrive inn hobbyer for navn for å reverse rekkefølgen, derretter få forslag for resten av listen.
# Jeg måtte endre rekkefølgen på de eksisterende print()-linjene, men ikke på selve variablene.
# Dette er fordi Python utfører print()-linjene ovenfra og ned.
# Bruker type() for å undersøke datatypen til hver variabel.
# Bruker print() for å vise datatypen i terminalen.

print(type(hobbyer))     # list - liste med flere elementer
print(type(er_student))  # bool - sann eller usann verdi
print(type(hoyde))       # float - desimaltall
print(type(alder))       # int - heltall
print(type(navn))        # str - tekst (string)

# print(type()) kombinerer to funksjoner.
# type() undersøker hvilken datatype verdien har, og print() skriver resultatet av denne undersøkelsen ut i terminalen.
# Uten print() ville type() undersøkt datatypen uten å vise resultatet.

# Jeg har valgt å skrive ut datatypene i motsatt rekkefølge, slik at de samsvarer med de reverserte utskriftene ovenfor.
# Rekkefølgen bestemmes av print()-linjene, ikke av variabeltilordningene.
# --- Refleksjon ---

# 1. Jeg måtte ikke flytte på selve variablene eller verdiene deres, men jeg måtte endre rekkefølgen på print()-linjene. Python utfører disse ovenfra og ned.
# 2. Python svarte med list, bool, float, int og str, som stemmer med datatypene i pensum. Python gjenkjenner datatypene automatisk ut fra hvordan verdiene er skrevet, uten at jeg trenger å bruke int() eller float().
# 3. Python må vite hvilken datatype en verdi har for å vite hvordan den skal behandles og hvilke operasjoner som er mulige.
# Tall kan regnes med, mens tekst kan settes sammen. Blanding av enkelte datatyper kan føre til feilmeldinger.
# Det er også mulig å konvertere mellom datatyper, men da kan informasjon gå tapt, som desimaler ved bruk av int().