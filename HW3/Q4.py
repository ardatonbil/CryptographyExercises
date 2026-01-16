def modular_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    if m == 1:
        return 0
    while a > 1:
        # q is quotient
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    if x1 < 0:
        x1 += m0
    return x1

N = 9810333543596894251 
C = 7067635412879729105 
e = 65537 
p = 0 #just to initialize
q = 0
start = int(pow(N, 0.5)) # prime factors are close to sqrt(N)

if (start % 2 == 0): # make sure start is odd
    start = start - 1

for i in range(start, N, 2): # increment by 2 to check only odd numbers
    if (N % i == 0):
        p = i
        q = N // i
        break

print(f"p: {int(p)}")
print(f"q: {int(q)}")
phi_N = (p-1)*(q-1)
d = modular_inverse(e, phi_N)
print(f"d: {int(d)}")
m = pow(C, d, N) # N is the modulus argument
print(f"m: {int(m)}")