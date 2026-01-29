# kaip visus duomenis nuskaityti ir sudeti į masyvą  :). I būdas, ne pats geriausias
import csv
def sarasasCSV():
    with open('04data.csv', 'r', encoding='utf-8') as f:
        csvReader = csv.reader(f)  # Sukuriame CSV skaitytuvą
        sarCSV = []
        for row in csvReader:
            sarCSV.append(row)
        return sarCSV


#print(sarasasCSV()) # įdomus rezultatas :)

# kaip visus duomenis nuskaityti ir sudeti į sarasa kuriame butu dict tipas? Gal šis geresnis?
def dictCSV():
    with open('04data.csv', 'r', encoding='utf-8') as f:
        f.seek(0) # kadangi skaitom antrą kartą tai del viso pikto grazinam i pradzia :)  
        csvReader = csv.DictReader(f)
        sar = []
        for row in csvReader:
            print(row)
            sar.append(row) 
            print(type(row)) 
# dictCSV()

# o jei norim gauti kitaip tai atrodis taip:
def dictKitas():
    with open('04data.csv', 'r', encoding='utf-8') as f:
        f.seek(0)
        csvReader = csv.DictReader(f)  # CSV skaitytuvas su stulpelių pavadinimais
            # Sukuriame žodyną, kur raktai yra eil_1, eil_2, ...
        duomenysDict = {f'eil_{i+1}': row for i, row in enumerate(csvReader)}

    # Spausdiname gautą žodyną
    for eilute, turinys in duomenysDict.items():
        print(eilute, ":", turinys)

dictKitas()