producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
}

winkelmandje = {}
while True:  # blijft vragen wat je wilt kopen tot je stop zegt
    for product in producten:
        keuze = input("Welk product wil je kopen? (typ stop om te stoppen): ").lower() # wat je koopt

        if keuze == "stop":
            break
        if keuze in producten:
            aantal = int(input("Hoeveel wil je kopen? "))
            winkelmandje.append(keuze)

            if aantal <= 0:
                print("Er is een fout opgetreden")

