import math

print("Írd be az első tag értékét: ")
a = float(input())

print("Írd be a második tag értékét: ")
b = float(input())

print("Írd be a kitevőt: ")
n = int(input())

def keplet(a, b, n):
    eredmeny = 0

    for k in range(n + 1):
        kombinacio = math.comb(n, k)
        tag = kombinacio * (a ** (n - k)) * (b ** k)
        eredmeny += tag
    return eredmeny

print(keplet(a, b, n))