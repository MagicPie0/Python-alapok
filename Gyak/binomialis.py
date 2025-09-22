print("Írja be a kísérletek számát: ")
n = int(input())

print("Írja be a sikerek számát: ")
k = int(input())

print("Írja be a sikerének valószinüségét: ")
p = float(input())

def keplet(n, k, p):
    kivalasztas = faktor(n) / (faktor(k) * faktor(n - k))
    return kivalasztas * p ** k * (1 - p) ** (n - k)

def faktor(szam):
    if szam == 0 or szam == 1:
        return 1
    return szam * faktor(szam - 1)

print(keplet(n, k, p))
