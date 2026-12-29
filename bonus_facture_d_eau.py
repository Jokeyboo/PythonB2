m2 = float(input())
if m2 <= 6:
    prix = m2 * 2
    print(prix)
elif m2 <= 14:
    prix = (6 * 2) + ((m2 - 6) * 5)
    print (prix)
else: 
    prix = (6 * 2) + (14 * 5) + ((m2 - 20) * 8)
    print (prix)