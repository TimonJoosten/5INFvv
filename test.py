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


def controleer_voorraad(product, producten_dict):
    """Controleert of de voorraad van een product 5 of minder stuks is en geeft een waarschuwing."""
    if producten_dict[product]["voorraad"] <= 5:
        print(f"Let op, van de stock van {product} zijn er nog maar {producten_dict[product]['voorraad']} stuks over.")


def vraag_winkelmandje(producten_dict):
    """Vraagt de gebruiker om producten toe te voegen aan het winkelmandje tot 'stop' wordt getypt."""
    mandje = {}
    while True:
        keuze = input("Welk product wil je kopen? (typ stop om te stoppen): ").lower()
        if keuze == "stop":
            break
        if keuze in producten_dict:
            try:
                aantal = int(input(f"Hoeveel '{keuze}' wil je kopen? "))
            except ValueError:
                print("Fout: Geef een geldig getal in.")
                continue
            
            if aantal <= 0:
                print("Er is een fout opgetreden")
            elif aantal > producten_dict[keuze]["voorraad"]:
                print(f"Fout: er zijn nog maar {producten_dict[keuze]['voorraad']} op voorraad.")
            else:
                producten_dict[keuze]["voorraad"] -= aantal
                if keuze in mandje:
                    mandje[keuze] += aantal
                else:
                    mandje[keuze] = aantal
        else:
            print("Dit product hebben we niet.")
    return mandje


def bereken_kassaticket(mandje, producten_dict):
    """Berekent de subtotalen, kortingen, btw-bedragen en het totaalbedrag, en print het kassaticket."""
    btw_6 = 0
    btw_21 = 0
    totaal_exclusief = 0

    for product in mandje:
        aantal = mandje[product]
        prijs = producten_dict[product]['prijs']
        btw = producten_dict[product]['btw']

        exclusief_btw = aantal * prijs
        
        if exclusief_btw >= 25:
            exclusief_btw = exclusief_btw * 0.9
            print("Korting 10%")
        
        totaal_exclusief += exclusief_btw
        
        if btw == 0.06:
            btw_6 += exclusief_btw * btw
        else:
            btw_21 += exclusief_btw * btw
        
        print(f"{product} | {aantal} x €{prijs:.2f} | Subtotaal: €{exclusief_btw:.2f}")

    inclusief_btw = totaal_exclusief + btw_6 + btw_21

    print("---------------------------------")
    print(f"Totaal exclusief btw: €{totaal_exclusief:.2f}")
    print(f"BTW 6%: €{btw_6:.2f}")
    print(f"BTW 21%: €{btw_21:.2f}")
    print("---------------------------------")
    print(f"TOTAAL INCLUSIEF BTW: €{inclusief_btw:.2f}")
    print("=================================")
    
    return inclusief_btw


def beheer_systeem(producten_dict):
    """Beheert het achterliggend winkelsysteem voor het toevoegen of aanpassen van producten na een wachtwoordcheck."""
    while True:
        wachtwoord = input("Geef het wachtwoord in om in het systeem van de winkel te komen: ")
        if wachtwoord == "AnderlechtisbeterdanGenk":
            break
        else:
            print("Dit is niet het juiste wachtwoord. Probeer het opnieuw.")

    while True:
        for prod in producten_dict:
            controleer_voorraad(prod, producten_dict)
            
        print("Optie 1: Voeg een extra product toe")
        print("Optie 2: Pas een product aan")
        print("Optie 3: Afsluiten")
        mogelijke_btwtarieven = [0.06, 0.21]
        optie = input("Welke optie wil je (1/2/3): ")
        
        if optie == "1":
            welk_product = input("Welk product zou je willen toevoegen: ").lower()
            if welk_product in producten_dict:
                print("Dit product staat al in het systeem.")
            else:
                try:
                    prijs = float(input("Aan welke prijs per stuk zou je dit willen verkopen: "))
                    btw = float(input("Welk btw-tarief heeft dit product: "))
                    voorraad = float(input("Welke voorraad is hier van ingeslaan: "))
                except ValueError:
                    print("Ongeldige invoer. Probeer opnieuw.")
                    continue
                
                producten_dict[welk_product] = {
                    "prijs": prijs, 
                    "btw": btw, 
                    "voorraad": voorraad
                }
                print(f"Dit is de nieuwe productenlijst: {producten_dict}")
                
        elif optie == "2":
            aanpassing = input("Welk product wil je aanpassen: ").lower()
            if aanpassing in producten_dict:
                wat = input("Wat wil je aanpassen (prijs, btw, voorraad): ").lower()
                if wat == "prijs":
                    try:
                        nieuwe_prijs = float(input(f"Wat is de nieuwe prijs van {aanpassing}: "))
                    except ValueError:
                        print("Ongeldige invoer.")
                        continue
                    producten_dict[aanpassing]['prijs'] = nieuwe_prijs
                    print(f"De prijs van {aanpassing} is aangepast naar {producten_dict[aanpassing]['prijs']}.")
                elif wat == "btw":
                    try:
                        nieuw_btwtarief = float(input(f"Wat is het nieuwe btw-tarief van {aanpassing}: "))
                    except ValueError:
                        print("Ongeldige invoer.")
                        continue
                    if nieuw_btwtarief in mogelijke_btwtarieven:
                        producten_dict[aanpassing]['btw'] = nieuw_btwtarief
                        print(f"De btw van {aanpassing} is aangepast naar {producten_dict[aanpassing]['btw']}.")
                    else:
                        print("Dit btw-tarief bestaat niet in België.")
                elif wat == "voorraad":
                    try:
                        nieuwe_voorraad = int(input(f"Hoeveel extra stuks van {aanpassing}: "))
                    except ValueError:
                        print("Ongeldige invoer.")
                        continue
                    producten_dict[aanpassing]['voorraad'] += nieuwe_voorraad
                    print(f"Dit is de nieuwe voorraad van {aanpassing}: {producten_dict[aanpassing]['voorraad']}.")
                else:
                    print("Fout opgetreden")
            else:
                print("Dit product hebben wij niet.")
                
        elif optie == "3":
            print("Geen probleem, fijne dag verder.")
            break
        else:
            print("Er is een fout opgetreden probeer het nog eens.")
    
    return producten_dict


# Hoofdprogramma (uitvoering)
winkelmandje = vraag_winkelmandje(producten)
print(f"Winkelmandje: {winkelmandje}")
totaal_bedrag = bereken_kassaticket(winkelmandje, producten)
producten = beheer_systeem(producten)