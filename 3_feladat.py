"""
Írj eljárást, amely paraméterül kapott 2 számot összehasonlít, és a képernyőre kiírja, melyik a nagyobb szám! Kezeld azt az esetet is, ha a két szám egyenlő!
"""
szam1 = int(input("Add meg az első számot:"))
szam2 = int(input("Add meg az második számot:"))

def nagyobb_kisebb(szam1, szam2):
    if szam1 > szam2:
        print(f"A nagyobbik szám: {szam1}")
    elif szam1 < szam2:
        print(f"A nagyobbik szám: {szam2}")
    elif szam1 == szam2:
        print("A két szám egyenlő")

nagyobb_kisebb(szam1, szam2)