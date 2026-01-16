def gf_multiply(a, b):
    POLY = 0x1E7
    product = 0
    for _ in range(8):
        if (b & 1):
            product ^= a #XOR operation
        high_bit = (a & 0x80) #check if highest bit is set
        a <<= 1 #left shift
        if high_bit: #if highest bit was set before shift
            a ^= POLY #reduce modulo the polynomial
        a &= 0xFF #keep a within 8 bits
        b >>= 1 #right shift b
    return product

val_a = 0b11111010
inverse = 1

for _ in range(254): # since we want a^(2^8 - 2) = a^254
    inverse = gf_multiply(inverse, val_a)

print(f"Inverse of a(x): {bin(inverse)[2:]}")