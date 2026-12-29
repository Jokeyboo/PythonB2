pn = int(input("Premier nombre: "))
dn = int(input("Deuxième nombre: "))
if pn > 0 and dn > 0:
    print ("Produit positif")
elif pn == 0 or dn == 0:
    print ("Produit nul")
elif pn < 0 and dn < 0:
    print ("Produit positif")
else: print ("Produit négatif")