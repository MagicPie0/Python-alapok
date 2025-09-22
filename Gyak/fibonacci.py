import math

print("Írd be az n számot: ")
n = int(input())

def keplet(n):
    elso_szorzat = 1 / math.sqrt(5)
    elso_zarojel = ((1 + math.sqrt(5)) / 2) ** n
    masodik_zarojel = ((1 - math.sqrt(5)) / 2) ** n

    return elso_szorzat * (elso_zarojel - masodik_zarojel)

print(keplet(n))