import time, sys

def isp(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def mp(a, b, m):
    r = 1
    x = a % m
    e = b
    while e > 0:
        if e & 1:
            r = (r * x) % m
        x = (x * x) % m
        e >>= 1
    return r

def ls(a, p):
    t1 = time.time()
    a2 = a % p
    pw = (p - 1) // 2
    v = mp(a2, pw, p)
    if v == p - 1:
        s = -1
    elif v == 1:
        s = 1
    else:
        s = 0
    t2 = time.time()
    mem = sys.getsizeof(a) + sys.getsizeof(p) + sys.getsizeof(a2) + sys.getsizeof(pw) + sys.getsizeof(v) + sys.getsizeof(s)
    print("\n--- Results ---")
    print("Legendre Symbol:", s)
    print("Time:", t2 - t1)
    print("Memory (bytes):", mem)
    print("-------------------------\n")

while True:
    print("Enter 0 to exit\n")
    a = int(input("Enter a: "))
    if a == 0:
        break
    p = int(input("Enter odd prime p: "))
    if p % 2 == 0 or not isp(p):
        print("Invalid p\n")
        continue
    ls(a, p)
