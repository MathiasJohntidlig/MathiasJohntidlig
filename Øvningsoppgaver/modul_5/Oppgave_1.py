def skriv_velkomst():
    print("Velkommen til Every Generic Eating Place!")
    print("Her har du menyen!")
def skriv_skillelinje():
    print("-" * 20)
def skriv_meny():
    skriv_skillelinje()
    print("--- Meny ---")
    print("1. Pizza")
    print("2. Burger")
    print("3. Salat")
    skriv_skillelinje()

skriv_velkomst()
# skriv_velkomst kaller på prosedyren for å skrive ut velkomstmeldingen
skriv_meny()
# skriv_meny kaller på prosedyren for å skrive ut menyen
