def faktor(szam):
    if szam == 0 or szam == 1:
        return 1
    return szam * faktor(szam - 1)

sz = int(input())
print(faktor(sz))
