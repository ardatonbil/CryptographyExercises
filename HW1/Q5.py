import math
# The extended Euclidean algorithm (EEA)
def egcd(a, b):
    x,y, u,v = 0,1, 1,0
    while a != 0:
        q, r = b//a, b%a
        m, n = x-u*q, y-v*q
        b,a, x,y, u,v = a,r, u,v, m,n
    gcd = b
    return gcd, x, y

# Modular inverse algorithm that uses EEA
def modinv(a, m):
    if a < 0:
        a = m+a
    gcd, x, y = egcd(a, m)
    if gcd != 1:
        return None  # modular inverse does not exist
    else:
        return x % m

coprimesWith900 = [] #possible alpha values are those coprime with 900
for alpha in range(900):
    if math.gcd(alpha, 900) == 1:
        coprimesWith900.append(alpha)

print("Number of lower coprimes with 900:", len(coprimesWith900))

alphabet ={'A':0, 'B':1, 'C':2, 'D':3, 'E':4, 'F':5, 'G':6, 'H':7, 'I':8, 'J':9, 'K':10, 'L':11, 'M':12, 'N':13, 
           'O':14, 'P':15, 'Q':16, 'R':17, 'S':18, 'T':19, 'U':20, 'V':21, 'W':22, 'X':23, 'Y':24, 'Z':25,     
           ',':26, '.':27,  '!':28, ' ':29}

inv_alphabet = {0:'A', 1:'B', 2:'C', 3:'D', 4:'E', 5:'F', 6:'G', 7:'H',
                8:'I', 9:'J', 10:'K', 11:'L', 12:'M', 13:'N', 14:'O', 15:'P',
                16:'Q', 17:'R', 18:'S', 19:'T', 20:'U', 21:'V', 22:'W', 23:'X',
                24:'Y', 25:'Z', 26:',', 27:'.', 28:'!', 29:' '}

word = "CIQZDVHJOYJJVZ!,PZXEZEHJVZJGZ.GDXVHABJBUFIEX!ENMFIKUBAK!FJBJBVLTVZZJSYBUVMFIGWOIJACOCY,JJAMBGMFIMTPZVMFITBGHDTFJBJSYXTZ.OAZMFILFZE.,WP" 

lastBigramEncrypted = alphabet['W'] * 30 + alphabet['P']  # WP, last bigram of the ciphertext
lastBigramPlain = alphabet['.'] * 30 + alphabet['X']  # .X (padded) , last bigram of the plaintext

for alpha in coprimesWith900: 
    beta = (lastBigramEncrypted - lastBigramPlain * alpha) % 900 
    # C = (alpha * P + beta) mod 900  =>  beta = (C - alpha * P) mod 900
    decrypted = ''
    alpha_inv = modinv(alpha, 900)
    for (letter1, letter0) in zip(word[::2], word[1::2]): #process two letters at a time
        poz1 = alphabet[letter1]
        poz0 = alphabet[letter0]
        poz = (poz1 * 30 + poz0)  #combine two letters into one number in base 30
        dezpoz = (alpha_inv * (poz - beta)) % 900 #apply affine decryption formula
        dezpoz1 = dezpoz // 30  #extract first letter
        dezpoz0 = dezpoz - dezpoz1 * 30  #extract second letter
        decrypted += inv_alphabet[dezpoz1] + inv_alphabet[dezpoz0] #append decrypted letters to result
    print(f"Possible decryption with alpha={alpha} and beta={beta}: {decrypted}")