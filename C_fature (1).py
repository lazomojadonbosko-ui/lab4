cmimi = float(input("Çmimi (Lek): "))
sasia = int(input("Sasia (copë): "))

if sasia < 0:
    print("Sasia e pavlefshme")
else:
    nentotal = cmimi * sasia
    karta = input("Ke kartë studenti? (po/jo): ").lower().strip()

    if karta == "po":
        zbritja = nentotal * 0.10
    else:
        zbritja = 0.0

    tvsh = (nentotal - zbritja) * 0.15
    total = nentotal - zbritja + tvsh

    print("------------------------------")
    print("Nën-total:", round(nentotal, 2), "Lek")
    print("Zbritja: 10% (Vlera:", round(zbritja, 2), "Lek)")
    print("TVSH (15%):", round(tvsh, 2), "Lek")
    print("Totali për pagesë:", round(total, 2), "Lek")
