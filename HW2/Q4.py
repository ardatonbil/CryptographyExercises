# taken from helper function file for HW1
def egcd(a, b):
    x,y, u,v = 0,1, 1,0
    while a != 0:
        q, r = b//a, b%a
        m, n = x-u*q, y-v*q
        b,a, x,y, u,v = a,r, u,v, m,n
    gcd = b
    return gcd, x, y

# taken from helper function file for HW1
def modular_inverse(a, m):
    if a < 0:
        a = m+a
    gcd, x, y = egcd(a, m)
    if gcd != 1:
        return None  # modular inverse does not exist
    else:
        return x % m

#n, a, and b change by cases given in Q4
n=26027666951815260437734987605038907540455146403605726622104604763282688035988
a=92569161548511803142814620832282950955357352408072832830812870955099340035854
b=1781338050780269179912941936712243184138000411054761503108133949956468105236

gcd, x, y = egcd(a,n)

print("gcd:", gcd)
all_solutions = []

if b % gcd != 0:
    print("No solutions exist")
    exit()
    
x = ((b // gcd) * modular_inverse(a // gcd, n // gcd)) % (n // gcd) # x_tilda
for i in range(gcd):
    all_solutions.append((x + i * (n // gcd)) % n) #all solutions
print(all_solutions)