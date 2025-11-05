"""
Írj eljárást, amely paraméterül kapott számról eldönti, és a képernyőre kiírja, hogy negatív, pozitív vagy nulla-e!
"""
input_szam = int(input("Kérek egy számot:"))

def szam_plusz_minusz(szam):
    if szam == 0:
        print("A szám nulla.")
    elif szam < 0:
        print("A szám negatív.")
    else:
        print("A szám pozitív")

szam_plusz_minusz(input_szam)