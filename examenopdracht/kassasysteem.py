producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
    "cola":         {"prijs": 2.20,  "btw": 0.21, "voorraad": 45},
    "chips":        {"prijs": 1.80,  "btw": 0.21, "voorraad": 25},
    "appel":        {"prijs": 0.75,  "btw": 0.06, "voorraad": 60},
    "banaan":       {"prijs": 0.85,  "btw": 0.06, "voorraad": 50},
    "koffie":       {"prijs": 2.00,  "btw": 0.21, "voorraad": 35},
    "thee":         {"prijs": 1.90,  "btw": 0.21, "voorraad": 30},
    "koek":         {"prijs": 1.25,  "btw": 0.21, "voorraad": 40},
    "potlood":      {"prijs": 0.60,  "btw": 0.21, "voorraad": 80},
    "gom":          {"prijs": 0.50,  "btw": 0.21, "voorraad": 65},
    "lijst":        {"prijs": 3.50,  "btw": 0.21, "voorraad": 15},
    "marker":       {"prijs": 2.10,  "btw": 0.21, "voorraad": 50},
    "snoep":        {"prijs": 1.00,  "btw": 0.21, "voorraad": 90},
    "kaasbroodje":  {"prijs": 3.10,  "btw": 0.06, "voorraad": 20},
    "chocomelk":    {"prijs": 1.95,  "btw": 0.06, "voorraad": 40},
    "map":          {"prijs": 2.45,  "btw": 0.21, "voorraad": 25}
}

mogelijke_btwtarieven = [0.06, 0.12, 0.21]

# variabelen klaarzetten voor het dagrapport
dag_omzet = 0
dag_btw = 0
dag_verkocht = {}

#print(f"Product: {gekozen_product} | Prijs: €{prijs} | BTW: {btw*100}% | Voorraad: {voorraad}")
def controleer_voorraad(product, producten):
        if producten[product]["voorraad"] <= 5:
            print(f"Let op, van de stock van {product} zijn er nog maar {producten[product]['voorraad']} stuks over.")

def voeg_product_toe(producten):
    welk_product = input("Welk product zou je willen toevoegen: ").lower()
    if welk_product in producten:
        print("Dit product staat al in het systeem.")
    else:
        try:
            prijs = float(input("Aan welke prijs per stuk zou je dit willen verkopen: "))
            btw = float(input("Welk btw-tarief heeft dit product: "))
            voorraad = int(input("Welke voorraad is hier van ingeslagen: "))
        except ValueError:
            print("Fout: Geef een geldig getal in.")
            return
        if btw in mogelijke_btwtarieven:
            prijs = round(prijs, 2)
            producten[welk_product] = {
                "prijs": prijs, 
                "btw": btw, 
                "voorraad": voorraad
        }
            print(f"Dit is de nieuwe productenlijst: {producten}")
        else:
            print("Geef een geldig btw-tarief in.")
            return
       
def pas_product_aan(producten):
    aanpassing = input("Welk product wil je aanpassen: ").lower()
    if aanpassing in producten:
        wat = input("Wat wil je aanpassen (prijs, btw, voorraad): ").lower()
        if wat == "prijs":
            try:
                nieuwe_prijs = float(input(f"Wat is de nieuwe prijs van {aanpassing}: "))
            except ValueError:
                print("Fout: Geef een geldig getal in.")
                return
            nieuwe_prijs = round(nieuwe_prijs,2)
            producten[aanpassing]['prijs'] = nieuwe_prijs
            print(f"De prijs van {aanpassing} is aangepast naar {producten[aanpassing]['prijs']}.")
        elif wat == "btw":
            try:
                nieuw_btwtarief = float(input(f"Wat is het nieuwe btw-tarief van {aanpassing} (kies tussen 0.06 en 0.12 en 0.21): "))
            except ValueError:
                print("Fout: Geef een geldig getal in.")
                return
            if nieuw_btwtarief in mogelijke_btwtarieven:
                producten[aanpassing]['btw'] = nieuw_btwtarief
                print(f"De btw van {aanpassing} is aangepast naar {producten[aanpassing]['btw']}.")
            else:
                print("Dit btw-tarief bestaat niet in België.")
        elif wat == "voorraad":
            try:
                nieuwe_voorraad = int(input(f"Hoeveel stuks wil je toevoegen of instellen voor {aanpassing}: "))
            except ValueError:
                print("Fout: Geef een geldig getal in.")
                return
            producten[aanpassing]['voorraad'] += nieuwe_voorraad
            print(f"Dit is de nieuwe voorraad van {aanpassing}: {producten[aanpassing]['voorraad']}.")
        else:
            print("Fout opgetreden")
    else:
        print("Dit product hebben wij niet.")

def dagrapport():
    if len(dag_verkocht) == 0:
        print("Er is nog niets verkocht dus er is nog geen gevuld dagrapport.")
    else:
        print("--- DAGRAPPORT ---")
        print(f"Totale omzet: €{dag_omzet:.2f}")
        print(f"Totale btw:   €{dag_btw:.2f}")
        best_product = max(dag_verkocht, key=dag_verkocht.get)
        best_aantal = dag_verkocht[best_product]
        print(f"Best verkochte product: {best_product}, ({best_aantal} stuks)")
        print("------------------")

while True:
    winkelmandje = {}

    while True:  # blijft vragen wat je wilt kopen tot je stop zegt
        keuze = input("Welk product wil je kopen? (typ stop om te stoppen): ").lower() # wat je koopt
        if keuze == "stop":
                break
        if keuze in producten:
            try:
                aantal = int(input(f"Hoeveel '{keuze}' wil je kopen? "))
            except ValueError:
                print("Fout: Geef een geldig getal in.")
                continue
            if aantal <= 0:
                print("Er is een fout opgetreden")
            elif aantal > producten[keuze]["voorraad"]:
                print(f"Fout: er zijn nog maar {producten[keuze]['voorraad']} op voorraad.")
            else:  #als het aantal groter is dan 0 en er voldoende voorraad is
                producten[keuze]["voorraad"] -= aantal  #doet het gekochte aantal af van de voorraad

                if keuze in winkelmandje:  # als het product al in het winkelmandje zit
                    winkelmandje[keuze] += aantal  # telt het nieuwe aantal op bij het bestaande aantal
                else:  # als het product nog niet in het winkelmandje zit
                    winkelmandje[keuze] = aantal  # voegt het product met het gekozen aantal toe aan het winkelmandje
        else:
            print("Dit product hebben we niet.")


    print(f"Winkelmandje: {winkelmandje}")

    btw_6 = 0
    btw_21 = 0
    totaal_exclusief = 0

    for product in winkelmandje:  # Loopt door alle producten in het winkelmandje
        aantal = winkelmandje[product]  # aantal gekochte producten 
        prijs = producten[product]['prijs']  # prijs per stuk 
        btw = producten[product]['btw']  # btw-percentage

        exclusief_btw = aantal * prijs #berekent bedrag van product zonder de btw
        
        if exclusief_btw >= 25: # als het bedrag hoger is dan 25 dan doet het 10% van het bedrag er af
                exclusief_btw = exclusief_btw * 0.9
                print("Korting 10%")
        
        totaal_exclusief += exclusief_btw # tel het subtotaal van dit product op bij het totaal exclusief btw
        
        if btw == 0.06:  # Controleert of het product 6% btw heeft
            btw_6 += exclusief_btw * btw  # Berekent en telt de btw van 6% op

        else:
            btw_21 += exclusief_btw * btw
        
        print(f"{product} | {aantal} x €{prijs:.2f} | Subtotaal: €{exclusief_btw:.2f}") #wat op het kassaticket komt


    inclusief_btw = totaal_exclusief + btw_6 + btw_21
    dag_btw += btw_6 # ik voeg de waardes van deze klanten toe voor het dagrapport
    dag_btw += btw_21
    dag_omzet += inclusief_btw
    for product, aantal in winkelmandje.items():
            if product in dag_verkocht:
                dag_verkocht[product] += aantal
            else:
                dag_verkocht[product] = aantal

    print("---------------------------------") #kassaticket
    print(f"Totaal exclusief btw: €{totaal_exclusief:.2f}")
    print(f"BTW 6%: €{btw_6:.2f}")
    print(f"BTW 21%: €{btw_21:.2f}")
    print("---------------------------------")
    print(f"TOTAAL INCLUSIEF BTW: €{inclusief_btw:.2f}")
    print("=================================")

    nieuwe_klant = input("Komt er een nieuwe klant (ja/nee): ").lower() #dezelfde while-lus van bovenaan die stopt als er geen nieuwe klant meer komt
    if nieuwe_klant != "ja": 
        break

while True:
        wachtwoord = input("Geef het wachtwoord in om in het systeem van de winkel te komen (stop om te stoppen): ")
        if wachtwoord == "AnderlechtisbeterdanGenk":
            break  # als het wachtwoord geraden is verlaat hij dit en gaat door naar het systeem
        if wachtwoord == "stop":
            print("Geen probleem, fijne dag nog.")
            break
        else:
            print("Dit is niet het juiste wachtwoord. Probeer het opnieuw.")

if wachtwoord == "AnderlechtisbeterdanGenk":
    while True:
        for product in producten:
                controleer_voorraad(product, producten) #alle producten aanroepen met minder of gelijk als 5 stuks op voorraad
        print("Optie 1: Voeg een extra product toe")
        print("Optie 2: Pas een product aan")
        print("Optie 3: Verwijder een product")
        print("Optie 4: Geef dagrapport")
        print("Optie 5: Afsluiten")
        optie = input("Welke optie wil je (1/2/3/4/5): ")
        if optie == "1":
            voeg_product_toe(producten)
        elif optie == "2":
            pas_product_aan(producten)
        elif optie == "3":
            verwijderd_product = input("Welk product wil je verwijderen: ").lower()
            if verwijderd_product in producten:
                del producten[verwijderd_product]
                print(f"{verwijderd_product} is verwijderd uit de productenlijst.")
            else:
                print("Dit product staat niet in de productenlijst.")
        elif optie == "4":
            dagrapport()
        elif optie == "5":
            print("Geen probleem, fijne dag verder.")
            break
        else:
            print("Er is een fout opgetreden probeer het nog eens.")



