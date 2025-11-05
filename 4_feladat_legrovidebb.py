"""
Írj egy programot, amely a felhasználótól bekér 3 szót, 
ezeket egy listában tárolja, és egy eljárás segítségével meghatározza, 
és a képernyőre kiírja, melyik a legrövidebb szó!
"""

szavak = []

szo1 = input("Add meg az első szót: ")
szo2 = input("Add meg a második szót: ")
szo3 = input("Add meg a harmadik szót: ")

szavak.append(szo1)
szavak.append(szo2)
szavak.append(szo3)

def legrovidebb_szo_kereso(szavak_listaja):
    legrovidebb = len(szavak_listaja[0])
    legrovidebb_szo = szavak_listaja[0]
    for szo in szavak_listaja:
        if len(szo) < legrovidebb:
            legrovidebb = len(szo)
            legrovidebb_szo = szo
    
    print(f"A legrövidebb szó: {legrovidebb_szo}. Karakterszáma: {legrovidebb}")


legrovidebb_szo_kereso(szavak)
