30/11 prompt: hoe maak ik hier een definitie van: if producten[product]["voorraad"] <= 5:
            print(f" Let op, van de stock van {product} zijn er nog maar {producten[product]["voorraad"]} stuks over")


Als je deze controle wilt hergebruiken in je code of netjes wilt opnemen, kun je er een **functie** van maken in Python. Een functie is een stukje herbruikbare code dat je een naam geeft.

Hier is hoe je er een definitie (`def`) van maakt:

```python
def controleer_voorraad(product, producten):
    """Controleert of de voorraad van een product onder of gelijk is aan 5."""
    if producten[product]["voorraad"] <= 5:
        print(f"Let op, van de stock van {product} zijn er nog maar {producten[product]['voorraad']} stuks over")

```

### Zo gebruik je deze functie in je programma:

Je roept de functie ergens na je berekeningen (bijvoorbeeld in een `for`-lus langs je winkelmandje of producten) op deze manier aan:

```python
for product in winkelmandje:
    # ... jouw berekeningen ...
    
    # Roep hier de functie aan
    controleer_voorraad(product, producten)

```

> **Tip over aanhalingstekens:** In je originele regel gebruik je dubbele aanhalingstekens binnen een f-string (`{producten[product]["voorraad"]}`). Omdat de f-string zelf ook al dubbele aanhalingstekens gebruikt (`f"..."`), kan dit in sommige Python-versies voor een foutmelding zorgen. Het is veiliger om **enkele aanhalingstekens** `['voorraad']` te gebruiken, zoals in het voorbeeld hierboven.

30/11 prompt: hoe bewerk ik de voorraad met het aantal dat er gekocht is te verminderen van de voorraad producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
}     (ik hou een logboek bij, geef een tekst die ik in mijn logboek kan zetten)

antwoord: Om de voorraad in een geneste dictionary (een dictionary binnen een dictionary) in Python te verminderen, gebruik je eerst de sleutel van het product en daarna de sleutel `"voorraad"`.

### Voorbeeld in Python

```python
producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
}

gekocht_product = "broodje"
aantal = 3

# Controleer of er genoeg voorraad is en pas deze aan
if producten[gekocht_product]["voorraad"] >= aantal:
    producten[gekocht_product]["voorraad"] -= aantal
    print(f"Nieuwe voorraad {gekocht_product}: {producten[gekocht_product]['voorraad']}")
else:
    print("Niet genoeg voorraad!")

```

**Hoe dit werkt:**

* `producten[gekocht_product]` haalt de gegevens van het specifieke product op (bijvoorbeeld `"broodje"`).
* `["voorraad"]` pakt specifiek het getal achter de voorraad.
* `-= aantal` trekt het gekochte aantal direct van de huidige voorraad af en slaat het nieuwe getal op.

---

### Tekst voor in je logboek

> **Update voorraadbeheer:**
> Ik heb de code aangepast zodat de voorraad automatisch wordt bijgewerkt na een aankoop. Omdat de producten zijn opgeslagen in een geneste dictionary, spreek ik de voorraad aan via twee sleutels achter elkaar: `producten[product]["voorraad"]`. Met de operator `-=` trek ik het gekochte aantal direct af van de bestaande voorraad. Daarnaast heb ik een `if`-controle toegevoegd om te voorkomen dat de voorraad onder nul kan zakken als een klant meer probeert te kopen dan er beschikbaar is.

27/11 prompt: Een kassaticket tonen: elke lijn met aantal, prijs en subtotaal, daarna totaal exclusief btw, btw per tarief (6 % en 21 %) en totaal inclusief btw. met deze code producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
}



# Haal de waarden op en sla ze op in losse variabelen
#prijs = producten[keuze]["prijs"]
#btw = producten[keuze]["btw"]
#voorraad = producten[keuze]["voorraad"]


#print(f"Product: {gekozen_product} | Prijs: €{prijs} | BTW: {btw*100}% | Voorraad: {voorraad}")

winkelmandje = {}
while True:  # blijft vragen wat je wilt kopen tot je stop zegt
    keuze = input("Welk product wil je kopen? (typ stop om te stoppen): ").lower() # wat je koopt
    if keuze == "stop":
            break
    if keuze in producten:
        aantal = int(input(f"Hoeveel '{keuze}' wil je kopen? "))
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


print(winkelmandje)
Je kunt je bestaande code behouden en onderaan, nadat de `while`-lus is afgelopen, een kassaticket toevoegen.

We gaan het volgende berekenen:

1. Per product: aantal, prijs per stuk en subtotaal.
2. Totaal exclusief btw.
3. Hoeveel btw je betaalt aan 6%.
4. Hoeveel btw je betaalt aan 21%.
5. Totaal inclusief btw.

## 1. Voeg deze code onderaan toe

Vervang `print(winkelmandje)` door:

python

```python
print("\n========== KASSATICKET ==========")

totaal_excl_btw = 0
btw_6 = 0
btw_21 = 0

for product in winkelmandje:  # Loopt door alle producten in het winkelmandje
    aantal = winkelmandje[product]  # Haalt het aantal gekochte producten op
    prijs = producten[product]["prijs"]  # Haalt de prijs per stuk op
    btw = producten[product]["btw"]  # Haalt het btw-percentage op

    subtotaal = aantal * prijs  # Berekent de prijs zonder btw voor dit product

    totaal_excl_btw += subtotaal  # Telt het subtotaal op bij het totaal exclusief btw

    if btw == 0.06:  # Controleert of het product 6% btw heeft
        btw_6 += subtotaal * btw  # Berekent en telt de btw van 6% op

    else:  # Als het product 21% btw heeft
        btw_21 += subtotaal * btw  # Berekent en telt de btw van 21% op

    print(f"{product} | {aantal} x €{prijs:.2f} | Subtotaal: €{subtotaal:.2f}")

totaal_incl_btw = totaal_excl_btw + btw_6 + btw_21  # Telt alle btw bij het totaal exclusief btw

print("---------------------------------")
print(f"Totaal exclusief btw: €{totaal_excl_btw:.2f}")
print(f"BTW 6%: €{btw_6:.2f}")
print(f"BTW 21%: €{btw_21:.2f}")
print("---------------------------------")
print(f"TOTAAL INCLUSIEF BTW: €{totaal_incl_btw:.2f}")
print("=================================")
```

## 2. Voorbeeld van het resultaat

Stel dat je koopt:

- 2 broodjes
- 3 schriften
- 1 balpen

Dan krijg je ongeveer dit kassaticket:

## KASSATICKET

OVERZICHT VAN JE AANKOPEN

| Product | Aantal | Subtotaal |
| --- | --- | --- |
| broodje | 2 x €2,80 | €5,60 |
| schrift | 3 x €1,65 | €4,95 |
| balpen | 1 x €0,95 | €0,95 |

Totaal exclusief btw: €11,50

BTW 6%: €0,34

BTW 21%: €1,24

# Totaal: €13,08

## 3. Belangrijk om te begrijpen

Deze drie regels zijn heel belangrijk:

python

```python
subtotaal = aantal * prijs
```

Vermenigvuldigt het aantal met de prijs per stuk.

python

```python
totaal_excl_btw += subtotaal
```

Telt alle subtotale bedragen bij elkaar op.

python

```python
btw_6 += subtotaal * btw
```

Berekent de btw en telt die op bij de btw van 6%.

Tip: `:.2f` zorgt ervoor dat bedragen altijd met twee cijfers na de komma worden getoond. Dat is handig voor eurobedragen.


27/11 prompt: makkelijk alternatief voor dit: winkelmandje.get(keuze, 0) + aantal

Hier is een kant-en-klare tekst voor je logboek met een makkelijker alternatief voor `winkelmandje.get(keuze, 0) + aantal`.

---

### Makkelijker alternatief voor `winkelmandje.get(keuze, 0) + aantal`

De methode `.get()` met een nul erbij is erg handig, maar als je dit lastig vindt om te onthouden of te lezen, kun je ook een eenvoudige `if-else`-controle gebruiken.

Hiermee controleer je eerst of het product al in het winkelmandje zit:

* **Zit het er al in?** Dan tel je het nieuwe aantal op bij het huidige aantal.
* **Zit het er nog niet in?** Dan zet je het aantal er gewoon los in.

#### Alternatieve code:

```python
# In plaats van: winkelmandje[keuze] = winkelmandje.get(keuze, 0) + aantal

# Kun je dit schrijven:
if keuze in winkelmandje:
    winkelmandje[keuze] += aantal  # Tel het aantal erbij op
else:
    winkelmandje[keuze] = aantal   # Voeg het product voor het eerst toe

```

### Waarom werkt dit?

* `winkelmandje[keuze] += aantal` is een kortere schrijfwijze voor `winkelmandje[keuze] = winkelmandje[keuze] + aantal`.
* Dit leest vaak wat makkelijker omdat je zelf stap voor stap in de code ziet gebeuren of het product al bestaat of niet.


27/11 prompt: hoe voeg je dingen die je gevraagd hebt met input toe aan een dictionary

Om gegevens die je via `input()` opvraagt toe te voegen aan een dictionary, gebruik je vierkante haken `[]` met daarin de sleutel (*key*) en wijs je daar met een `=`-teken de waarde (*value*) aan toe: `dictionary[sleutel] = waarde`.

Hieronder staat een kant-en-klare uitleg met voorbeelden om direct in je logboek te plakken.

---

### Basisprincipe: `input()` toevoegen aan een dictionary

Je vraagt eerst de gegevens op en slaat deze op in variabelen. Daarna koppel je die variabelen aan de dictionary.

```python
# Maak een lege dictionary
winkelmandje = {}

# 1. Vraag de gegevens op met input()
product = input("Welk product wil je toevoegen? ")
aantal = int(input("Hoeveel wil je er? "))

# 2. Voeg de input toe aan de dictionary (sleutel = waarde)
winkelmandje[product] = aantal

print(winkelmandje)  # Voorbeeld output: {'broodje': 3}

```

---

### Uitgebreide opties voor je logboek

#### Optie 1: Bestaande waarde optellen (als de sleutel al bestaat)

Als de gebruiker hetzelfde product nog een keer kiest, wil je niet dat het oude aantal wordt overschreven, maar dat het erbij wordt opgeteld. Gebruik daarvoor `.get()`:

```python
winkelmandje = {"broodje": 2}

product = input("Welk product? ")       # Gebruiker typt: broodje
aantal = int(input("Hoeveel? "))         # Gebruiker typt: 3

# Tel het nieuwe aantal op bij het bestaande aantal (standaard 0 als hij nog niet bestaat)
winkelmandje[product] = winkelmandje.get(product, 0) + aantal

print(winkelmandje)  # Output: {'broodje': 5}

```

#### Optie 2: Meerdere eigenschappen opslaan (geneste dictionary)

Wil je van één product meerdere dingen opslaan (zoals prijs én voorraad), dan maak je als waarde een nieuwe dictionary aan tussen accolades `{}`:

```python
producten = {}

naam = input("Naam van het nieuwe product: ")
prijs = float(input("Wat is de prijs? "))
voorraad = int(input("Wat is de voorraad? "))

# Voeg een nieuwe dictionary toe onder de naam van het product
producten[naam] = {
    "prijs": prijs,
    "voorraad": voorraad
}

print(producten)
# Output: {'appel': {'prijs': 0.5, 'voorraad': 20}}

```


27/11 prompt: waar zit de fout hier: winkelmandje = {}
while True:  # blijft vragen wat je wilt kopen tot je stop zegt
    for product in producten:

        if keuze == "stop":
            break
        if keuze in producten:
            aantal = int(input("Hoeveel wil je kopen? "))
            winkelmandje.append(keuze)
            producten[keuze]["voorraad"] -= aantal

            if aantal <= 0:
                print("Er is een fout opgetreden")        (ik hoe een logboek bij noteer dat als tekst zodat ik het daar in kan zetten)

---

antwoord: ### Gevonden fouten in de code

1. **De variabele `keuze` bestaat nog niet:** In de code wordt gecontroleerd op `if keuze == "stop":`, maar er is nergens aan de gebruiker gevraagd om een keuze in te voeren met `input()`.
2. **Onnodige `for`-loop:** De regel `for product in producten:` zorgt ervoor dat de code voor élk product in de lijst dezelfde controle opnieuw uitvoert, terwijl `if keuze in producten:` zelf al controleert of het product bestaat.
3. **Verkeerde methode voor een dictionary (`.append()`):** `winkelmandje = {}` is een dictionary, maar `.append()` werkt alleen bij een lijst (`[]`). Voor een dictionary moet je het aantal toewijzen via `winkelmandje[keuze] = aantal`.
4. **Verkeerde plek van `break`:** Omdat de `break` in de `for`-loop stond, stopte alleen die binnenste loop en niet de `while True`-loop. Het programma blijft dan oneindig doorgaan.
5. **Te late controle op het aantal:** De voorraad wordt al verlaagd (`-= aantal`) *voordat* wordt gecontroleerd of het aantal wel groter is dan 0 (`if aantal <= 0:`). Als iemand `-5` invoert, wordt de voorraad dus eerst foutief aangepast.
6. **Geen controle op voldoende voorraad:** Als de voorraad `5` is en iemand koopt er `10`, wordt de voorraad negatief (`-5`).

---

### Verbeterde code

```python
winkelmandje = {}

while True:
    keuze = input("Welk product wil je kopen? (typ 'stop' om te stoppen): ").lower()

    if keuze == "stop":
        break

    if keuze in producten:
        aantal = int(input("Hoeveel wil je kopen? "))

        if aantal <= 0:
            print("Fout: het aantal moet groter zijn dan 0.")
        elif aantal > producten[keuze]["voorraad"]:
            print(f"Fout: er zijn nog maar {producten[keuze]['voorraad']} op voorraad.")
        else:
            # Voeg toe aan winkelmandje (tel op als het product er al in zit)
            winkelmandje[keuze] = winkelmandje.get(keuze, 0) + aantal
            # Verlaag de voorraad
            producten[keuze]["voorraad"] -= aantal
            print(f"{aantal}x {keuze} toegevoegd aan je winkelmandje.")
    else:
        print("Dit product bestaat niet.")

print("Jouw winkelmandje:", winkelmandje)

```

### Belangrijkste verbeteringen voor het logboek

* **`input()` toegevoegd** aan het begin van de `while`-loop om de keuze van de gebruiker op te vragen.
* **De `for`-loop verwijderd**, zodat `break` nu direct de `while`-loop stopt bij het typen van `"stop"`.
* **`.append()` vervangen** door `winkelmandje[keuze] = winkelmandje.get(keuze, 0) + aantal`, zodat het juiste aantal per product in de dictionary wordt opgeslagen.
* **Validatie toegevoegd** zodat de voorraad pas wordt verlaagd nadat is gecontroleerd of het aantal groter is dan 0 én of er genoeg voorraad is.


27/11 prompt: hoe haal ik meerdere dingen uit een dictionary, voorbeeld producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
}     als ik hier de variabele van prijs, btw en voorraad wil halen (ik hou een logboek bij, zorg ervoor dat ik dit antwoord kan kopieren en daar in zetten)

antwoord: Om meerdere waarden (zoals prijs, btw en voorraad) tegelijk uit een geneste dictionary in Python te halen, kun je gebruikmaken van **dictionary unpacking** of de waardes één voor één toewijzen aan losse variabelen.

Hieronder staat een duidelijke uitleg met kant-en-klare codevoorbeelden voor je logboek.

---

### Methode 1: Waarden ophalen voor één specifiek product

Als je de gegevens van één gekozen product (bijvoorbeeld `"broodje"`) wilt opslaan in aparte variabelen, gebruik je twee sets vierkante haken `[][]` achter elkaar.

```python
producten = {
    "broodje":      {"prijs": 2.80,  "btw": 0.06, "voorraad": 30},
    "water":        {"prijs": 1.10,  "btw": 0.06, "voorraad": 50},
    "schrift":      {"prijs": 1.65,  "btw": 0.21, "voorraad": 40},
    "balpen":       {"prijs": 0.95,  "btw": 0.21, "voorraad": 100},
    "rekenmachine": {"prijs": 14.90, "btw": 0.21, "voorraad": 5},
}

# Kies het product
gekozen_product = "broodje"

# Haal de waarden op en sla ze op in losse variabelen
prijs = producten[gekozen_product]["prijs"]
btw = producten[gekozen_product]["btw"]
voorraad = producten[gekozen_product]["voorraad"]

print(f"Product: {gekozen_product} | Prijs: €{prijs} | BTW: {btw*100}% | Voorraad: {voorraad}")

```

### Methode 2: Alle waarden in één keer op één regel (sneller)

Je kunt ook `.values()` gebruiken om de drie waarden direct uit te pakken in drie variabelen tegelijk. *Let op: dit werkt alleen als de volgorde in de dictionary altijd exact hetzelfde is (eerst prijs, dan btw, dan voorraad).*

```python
# Pak alle waarden van 'water' direct uit in drie variabelen
prijs, btw, voorraad = producten["water"].values()

print(prijs)     # Output: 1.10
print(btw)       # Output: 0.06
print(voorraad)  # Output: 50

```

### Methode 3: Door alle producten heen loopen

Wil je de gegevens van **alle** producten achter elkaar uitlezen en verwerken? Gebruik dan een `for`-loop met `.items()`.

```python
for naam, gegevens in producten.items():
    prijs = gegevens["prijs"]
    btw = gegevens["btw"]
    voorraad = gegevens["voorraad"]
    
    print(f"{naam.capitalize()}: €{prijs:.2f} (BTW: {btw*100:.0f}%) - Nog {voorraad} op voorraad.")

```