import math

szam_parok = [
    (12, 18),
    (20, 30),
    (8, 14),
    (45, 60),
    (7, 13),
    (24, 36)
]

def keplet(szam_parok, index = 0):
    if index >= len(szam_parok):
        return []
    
    a,b = szam_parok[index]

    lnko = math.gcd(a, b)

    return [lnko] + keplet(szam_parok, index + 1)

print(keplet(szam_parok))
