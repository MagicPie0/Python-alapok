#Sorozat összegének számítása

print("Írd be a sorozat első elemét: ")
a1 = int(input())

print("Írd be a q értékét: ")
q = int(input())

print("Írd be hogy hogy hány tag összegét számoljam ki: ")
n = int(input())

def keplet(a1, q, n):
    s = 0
    if q != 1:
        s = a1 * ((q ** n - 1) / (q - 1))
    else:
        s = a1 * n
    return s

print("Összeg: ", keplet(a1, q, n))