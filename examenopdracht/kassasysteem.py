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

def controleer_voorraad(product, producten):
        if producten[product]["voorraad"] <= 5: # door de functie gaat die alle producten hun voorraden af, later wordt die aangeroepen en zegt hij welke er 5 of minder op voorraad hebben
            print(f"Let op, van de stock van {product} zijn er nog maar {producten[product]['voorraad']} stuks over.")

def voeg_product_toe(producten):
    welk_product = input("Welk product zou je willen toevoegen: ").lower() # vragen welk product
    if welk_product in producten: #geeft een melding dat het product al in het systeem staat
        print("Dit product staat al in het systeem.")
    else: #als dat product er nog niet in staat
        try:
            prijs = float(input("Aan welke prijs per stuk zou je dit willen verkopen: ")) # gaat bij alle inputs na of het wel een komma-of geheel getal is
            btw = float(input("Welk btw-tarief heeft dit product: "))
            voorraad = int(input("Welke voorraad is hier van ingeslagen: "))
        except ValueError:
            print("Fout: Geef een geldig getal in.")
            return
        if btw in mogelijke_btwtarieven:
            if prijs <= 0:
                print("Prijs moet hoger dan 0 zijn.")
            else: # checkt of voorraad en prijs geen negatieve getallen zijn anders gaat hij het niet uitvoeren en print hij dat er een fout is
                prijs = round(prijs, 2)
                if voorraad < 0:
                    print("Dit getal (voorraad) mag niet negatief zijn.")
                else:
                    producten[welk_product] = {
                        "prijs": prijs, 
                        "btw": btw, 
                        "voorraad": voorraad
                } # voegt het toe aan producten, prijs btw en voorraad zijn de variabelen die ik eerder in gaf en die worden onder die keys opgeslagen
                    print(f"Dit is de nieuwe productenlijst: {producten}") 
        else:
            print("Geef een geldig btw-tarief in.") # als het ingegeven btw-tarief niet in de btw-tarieven van de lijst bovenaan staan
            return
       
def pas_product_aan(producten):
    aanpassing = input("Welk product wil je aanpassen: ").lower() # variabele aanmaken van welk product verandert moet worden
    if aanpassing in producten: # kijkt of het gekozen product om aan te passen wel in het systeem zit
        wat = input("Wat wil je aanpassen (prijs, btw, voorraad): ").lower() 
        if wat == "prijs":
            try:
                nieuwe_prijs = float(input(f"Wat is de nieuwe prijs van {aanpassing}: "))
            except ValueError:
                print("Fout: Geef een geldig getal in.") # kijkt of het ingegeven getal wel een getal is, anders print die dat er een foutmelding is
                return
            if nieuwe_prijs <= 0:
                print("Prijs moet hoger dan 0 zijn.")
            elif nieuwe_prijs == producten[aanpassing]['prijs']: # kijkt of nieuw ingegeven prijs verschilt van oorspronkelijke prijs
                print("Dit is hetzelfde als de vorige prijs.")
            else:
                nieuwe_prijs = round(nieuwe_prijs,2) # prijs kan maar maximaal met 2 getallen achter de komma
                producten[aanpassing]['prijs'] = nieuwe_prijs # past de oorspronkelijke prijs aan naar de nieuwe ingegeven prijs
                print(f"De prijs van {aanpassing} is aangepast naar {producten[aanpassing]['prijs']}.")
        elif wat == "btw":
            nieuw_btwtarief = float(input(f"Wat is het nieuwe btw-tarief van {aanpassing}: "))
            
            if nieuw_btwtarief in mogelijke_btwtarieven: # kijkt na of het ingegeven tarief wel in de mogelijke tarieven zit
                if nieuw_btwtarief == producten[aanpassing]['btw']: # kijkt of het nieuw ingegeven btw-tarief verschilt van het oorspronkelijke
                    print("Dit btw-tarief had dit product al.")
                else:
                    producten[aanpassing]['btw'] = nieuw_btwtarief # past het oorspronkelijke aan naar het ingegeven
                    print(f"De btw van {aanpassing} is aangepast naar {producten[aanpassing]['btw']}.")
            else:
                print("Dit btw-tarief bestaat niet in België.") # geeft deze melding als de input niet bestaat in de lijst van mogelijke tarieven
        elif wat == "voorraad":
            meer_of_minder = input("Wil je de voorraad verminderen of vermeerderen: ").lower() # vraagt of de voorraad vermindert of vermeerdert moet worden
            if meer_of_minder == "vermeerderen":
                try:
                    nieuwe_voorraad = int(input(f"Hoeveel stuks wil je toevoegen voor {aanpassing}: ")) 
                except ValueError: # kijkt na of de input wel echt een getal is
                    print("Fout: Geef een geldig getal in.")
                    return
                if nieuwe_voorraad < 0: # controleert of input als het een correct getal is of het dan ook wel positief is
                    print("Dit mag niet negatief zijn.")
                else:
                    producten[aanpassing]['voorraad'] += nieuwe_voorraad # input wordt bij het oorspronkelijke geteld
                    print(f"Dit is de nieuwe voorraad van {aanpassing}: {producten[aanpassing]['voorraad']}.")
            elif meer_of_minder == "verminderen":
                try:
                    nieuwe_voorraad = int(input(f"Hoeveel stuks wil je verminderen voor {aanpassing}: "))
                except ValueError: # kijkt of de input wel een correct getal is
                    print("Fout: Geef een geldig getal in.")
                    return
                if nieuwe_voorraad < 0: # controleert of het ingegeven getal wel positief is
                    print("Dit mag niet negatief zijn.")
                else:
                    if producten[aanpassing]['voorraad'] - nieuwe_voorraad < 0: # kijkt of het wel mogelijk is, voorraaad kan niet negatief worden
                        print(f"Dit kan niet, negatieve voorraad is niet mogelijk. Huidige voorraad: {producten[aanpassing]['voorraad']}")
                    else:
                        producten[aanpassing]['voorraad'] -= nieuwe_voorraad # als het mogelijk is wordt de input van de oorspronkelijke voorraad afgetrokken
                        print(f"Dit is de nieuwe voorraad van {aanpassing}: {producten[aanpassing]['voorraad']}.")
            else:
                print("Dit is niet één van de keuzes.") # als gebruiker niet vermeerderen of verminderen ingeeft
        else:
            print("Fout opgetreden") # als gebruiker niet één van de opties (prijs, btw, voorraad) ingeeft
    else:
        print("Dit product hebben wij niet.") # gebruiker geeft product in dat niet in het systeem staat

def dagrapport():
    if len(dag_verkocht) == 0: # dag_verkocht is de dictionary van alles dat verkocht is op een dag dus als daar niks in staat is er niks gekocht, len kijkt hoeveel sleutels er in de dictionary zitten
        print("Er is nog niets verkocht dus er is nog geen gevuld dagrapport.")
    else:
        print("--- DAGRAPPORT ---")
        print(f"Totale omzet: €{dag_omzet:.2f}") # variabele dag_omzet wordt telkens gevuld wanneer er iets gekocht wordt en wordt hier afgerond op 2 getallen na de komma
        print(f"Totale btw:   €{dag_btw:.2f}") # variabele dag_btw wordt telkens gevuld wanneer er iets gekocht wordt met de btw en wordt hier afgerond op 2 getallen na de komma
        best_product = max(dag_verkocht, key=dag_verkocht.get) # .get geefft standaardwaarde terug als key niet bestaat # max houdt hoogste element bij
        # voor elke sleutel product wordt dag_verkocht.get(product) in het systeem aangeroepen, dat haalt het verkochte aantal van het product op
        # eerste dag_verkocht bepaalt uit welke items gekozen wordt, key=dag_verkocht.get bepaalt op basis waarvan de items vergeleken worden
        best_aantal = dag_verkocht[best_product] # kijkt in de dictionary van dag_verkocht waar hij naar het best_product kijkt en daar haalt hij het aantal uit
        print(f"Best verkochte product: {best_product}, ({best_aantal} stuks)")
        print("------------------")

while True:
    winkelmandje = {}

    while True:  # blijft vragen wat je wilt kopen tot je stop zegt
        keuze = input("Welk product wil je kopen? (typ stop om te stoppen): ").lower() # wat je koopt
        if keuze == "stop": # als gebruiker stop in geeft stopt hij met de while en met te vragen wat hij wil kopen
            break
        if keuze in producten: # controleert of het gevraagde product wel in de productenlijst staat
            try:
                aantal = int(input(f"Hoeveel '{keuze}' wil je kopen? "))
            except ValueError: # checkt of het gekozen aantal wel een correct getal is
                print("Fout: Geef een geldig getal in.")
                continue
            if aantal <= 0: # controleert of er wel een correct aantal gekozen
                print("Er is een fout opgetreden")
            elif aantal > producten[keuze]["voorraad"]: # controleert of het gekozen aantal niet groter is dan de voorraad, als dat wel zo is geeft hij een melding en wordt het niet in het winkelmandje gezet
                print(f"Fout: er zijn nog maar {producten[keuze]['voorraad']} op voorraad.")
            else:  #als het aantal groter is dan 0 en er voldoende voorraad is
                producten[keuze]["voorraad"] -= aantal  # doet het gekochte aantal af van de voorraad

                if keuze in winkelmandje:  # als het product al in het winkelmandje zit
                    winkelmandje[keuze] += aantal  # telt het nieuwe aantal op bij het bestaande aantal
                else:  # als het product nog niet in het winkelmandje zit
                    winkelmandje[keuze] = aantal  # voegt het product met het gekozen aantal toe aan het winkelmandje
        else:
            print("Dit product hebben we niet.") # geeft melding als het product niet in de productenlijst staat


    print(f"Winkelmandje: {winkelmandje}")
# variabelen om later te vullen voor de berekenen
    btw_6 = 0
    btw_21 = 0
    totaal_exclusief = 0

    for product in winkelmandje:  # Loopt door alle producten in het winkelmandje
        aantal = winkelmandje[product]  # aantal per gekocht product 
        prijs = producten[product]['prijs']  # prijs per gekocht product
        btw = producten[product]['btw']  # btw-percentage per gekocht product
        
        subtotaal = aantal * prijs #berekent bedrag van product zonder de btw
        totaal_exclusief += subtotaal # tel het subtotaal van dit product op bij het totaal exclusief btw
        
        print(f"{product} | {aantal} x €{prijs:.2f} | Subtotaal: €{subtotaal:.2f}") # wat op het kassaticket komt per gekocht product
    

    korting = 1 # als het totale bedrag kleiner is dan 25 wordt er gewoon maal 1 gedaan (maakt dus geen verschil)
    if totaal_exclusief >= 25:  # als het bedrag hoger is dan 25 of gelijk aan dan doet het 10% van het bedrag er af
        korting = 0.9 # wordt maal gedaan als het bedrag wel hoger is dan 25, dan is de korting er bij ingerekent
        totaal_exclusief *= korting # korting op het totale bedrag, wordt later zo met korting op het kassaticket geprint
        print("Korting 10%")
        for product in winkelmandje:
            aantal = winkelmandje[product]  # aantal per gekocht ptoduct
            prijs = producten[product]['prijs']  # prijs per product
            btw = producten[product]['btw']  # btw-percentage per product
            subtotaal_met_korting = winkelmandje[product] * producten[product]['prijs'] * korting # berekent van alle producten het subtotaal met de korting, daar wordt later de btw op berekent
            if btw == 0.06:  # Controleert of het product 6% btw heeft
                btw_6 += subtotaal_met_korting * btw  # berekent en telt de btw van 6% op, dat bedrag van btw wordt aan de variabele bij geteld

            else:
                btw_21 += subtotaal_met_korting * btw # berekent en telt de btw van 21% op, dat bedrag van btw wordt aan de variabele bij geteld

    if totaal_exclusief < 25: # zonder korting, als het bedrag minder dan 25 euro is
        for product in winkelmandje:
            aantal = winkelmandje[product]  # aantal per gekocht product
            prijs = producten[product]['prijs']  # prijs per gekocht product
            btw = producten[product]['btw']  # btw-percentage
            if btw == 0.06:  # Controleert of het product 6% btw heeft
                btw_6 += subtotaal * btw  # berekent en telt de btw van 6% op, dit bedrag wordt bijgeteld bij de variabele

            else:
                btw_21 += subtotaal * btw # berekent en telt de btw van 21% op, dit bedrag wordt bijgeteld bij de variabele

                

    inclusief_btw = totaal_exclusief + btw_6 + btw_21 # het totale eindbedrag
    
    
    dag_btw += btw_6 # de btw wordt bij het btw-bedrag van de totale dag bij geteld (voor dagrapport)
    dag_btw += btw_21 # de btw wordt bij het btw-bedrag van de totale dag bij geteld (voor dagrapport)
    dag_omzet += inclusief_btw # het totale bedrag wordt toegevoegd aan de totale omzet (voor dagrapport)
    for product, aantal in winkelmandje.items(): 
            if product in dag_verkocht: # als het product al gekocht was wordt het nieuwe gekochte aantal bijgeteld bij het oorspronelijke (voor dagrapport)
                dag_verkocht[product] += aantal
            else:
                dag_verkocht[product] = aantal

    print("---------------------------------") #kassaticket
    print(f"Totaal exclusief btw: €{totaal_exclusief:.2f}") # bedrag op 2 getallen na de komma
    print(f"BTW 6%: €{btw_6:.2f}") # totaal van alle btw van 6 procent
    print(f"BTW 21%: €{btw_21:.2f}") # totaal van alle btw van 21 procent
    print("---------------------------------")
    print(f"TOTAAL INCLUSIEF BTW: €{inclusief_btw:.2f}")
    print("=================================")

    nieuwe_klant = input("Komt er een nieuwe klant (ja/nee): ").lower() # dezelfde while-lus van bovenaan die stopt als er geen nieuwe klant meer komt
    if nieuwe_klant != "ja": # bij elk ander antwoord dan ja wordt de grote while stopgezet en gaat het door naar het wachtwoord
        break

while True:
        wachtwoord = input("Geef het wachtwoord in om in het systeem van de winkel te komen (stop om te stoppen): ")
        if wachtwoord == "AnderlechtisbeterdanGenk":
            break  # als het wachtwoord geraden is verlaat hij dit en gaat door naar het systeem
        if wachtwoord == "stop":
            print("Geen probleem, fijne dag nog.")
            break
        else:
            print("Dit is niet het juiste wachtwoord. Probeer het opnieuw.") # blijft nieuwe kansen geven tot het wachtwoord geraden is of de gebruiker stopt

if wachtwoord == "AnderlechtisbeterdanGenk": # zorgt ervoor dat je alleen in het systeem raakt met het juiste wachtwoord
    while True:
        for product in producten:
            controleer_voorraad(product, producten) #alle producten aanroepen met minder of gelijk als 5 stuks op voorraad (functie van bovenaan wordt hier aangeroepen)

        print("Optie 1: Toon productenlijst") # alle opties worden geprint
        print("Optie 2: Voeg een extra product toe")
        print("Optie 3: Pas een product aan")
        print("Optie 4: Verwijder een product")
        print("Optie 5: Geef dagrapport")
        print("Optie 6: Afsluiten")

        optie = input("Welke optie wil je (1/2/3/4/5/6): ") # vraagt welke optie gebruiker wil

        if optie == "1":
            print(f"Hier is de productenlijst: {producten}") # productenlijst wordt geprint
        elif optie == "2":
            voeg_product_toe(producten) # functie van bovenaan wordt aangeroepen
        elif optie == "3":
            pas_product_aan(producten) # functie van bovenaan wordt aangeroepen
        elif optie == "4":
            verwijderd_product = input("Welk product wil je verwijderen: ").lower() # vraagt gebruiker welk product verwijderd moet worden

            if verwijderd_product in producten: # controleert of het gekozen product in de productenlijst staat
                del producten[verwijderd_product] # verwijdert item in productenlijst
                print(f"{verwijderd_product} is verwijderd uit de productenlijst.")
            else: # geeft deze melding als het gekozen product in de productenlijst staat
                print("Dit product staat niet in de productenlijst.")
        elif optie == "5":
            dagrapport() # functie van bovenaan wordt aangeroepen
        elif optie == "6":
            print("Geen probleem, fijne dag verder.")
            break # stopt de while-lus van het systeem als gebruiker deze optie kiest
        else:
            print("Er is een fout opgetreden. Probeer het nog eens.") # als gebruiker geen enkel van 6 opties ingeeft



