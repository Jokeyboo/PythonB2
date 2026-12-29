prix1 = int(input('Prix: '))
heure = int(input('Heure: '))
bonus = prix1 * 1.5
if heure < 0 or heure > 23:
    print ("Erreure")
elif heure < 6 or heure >= 20:
    prix = bonus
    print ('Prix: ', prix)
else: print ("Prix: ", prix1)