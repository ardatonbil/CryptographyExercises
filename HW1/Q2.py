import math
lowercase = {'a':0, 'b':1, 'c':2, 'd':3, 'e':4, 'f':5, 'g':6, 'h':7, 'i':8,
         'j':9, 'k':10, 'l':11, 'm':12, 'n':13, 'o':14, 'p':15, 'q':16,
         'r':17, 's':18,  't':19, 'u':20, 'v':21, 'w':22, 'x':23, 'y':24,
         'z':25}

uppercase ={'A':0, 'B':1, 'C':2, 'D':3, 'E':4, 'F':5, 'G':6, 'H':7, 'I':8,
         'J':9, 'K':10, 'L':11, 'M':12, 'N':13, 'O':14, 'P':15, 'Q':16,
         'R':17, 'S':18,  'T':19, 'U':20, 'V':21, 'W':22, 'X':23, 'Y':24,
         'Z':25}

inv_lowercase = {0:'a', 1:'b', 2:'c', 3:'d', 4:'e', 5:'f', 6:'g', 7:'h', 8:'i',
         9:'j', 10:'k', 11:'l', 12:'m', 13:'n', 14:'o', 15:'p', 16:'q',
         17:'r', 18:'s', 19:'t', 20:'u', 21:'v', 22:'w', 23:'x', 24:'y',
         25:'z'}

inv_uppercase = {0:'A', 1:'B', 2:'C', 3:'D', 4:'E', 5:'F', 6:'G', 7:'H',
                 8:'I', 9:'J', 10:'K', 11:'L', 12:'M', 13:'N', 14:'O', 15:'P',
                 16:'Q', 17:'R', 18:'S', 19:'T', 20:'U', 21:'V', 22:'W', 23:'X',
                 24:'Y', 25:'Z'}

letter_count = {'A':0, 'B':0, 'C':0, 'D':0, 'E':0, 'F':0, 'G':0, 'H':0, 'I':0,
         'J':0, 'K':0, 'L':0, 'M':0, 'N':0, 'O':0, 'P':0, 'Q':0,
         'R':0, 'S':0,  'T':0, 'U':0, 'V':0, 'W':0, 'X':0, 'Y':0, 'Z':0}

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
    
def Affine_Dec(ptext, alpha, beta): #decryption function with alpha and beta separated from the key struct given in hw01_helper.py
    plen = len(ptext)
    ctext = ''
    for i in range (0,plen):
        letter = ptext[i]
        if letter in lowercase:
            poz = lowercase[letter]
            poz = (alpha*poz+beta)%26
            #print poz
            ctext += inv_lowercase[poz]
        elif letter in uppercase:
            poz = uppercase[letter]
            poz = (alpha*poz+beta)%26
            ctext += inv_uppercase[poz]
        else:
            ctext += ptext[i]
    return ctext

word = "Lnecbpe minadzh ecviv ldt qb mbnqe nq ovnqr dq nqknankpdu."

for letter in word.upper(): #convert to uppercase to match keys in letter_count
    if letter in letter_count:
        letter_count[letter] += 1 #increment count for each letter found
        
for letter in letter_count:
    print(f"{letter}: {letter_count[letter]}") #print the count for each letter found
    
maxFrequentLetterUpperCaseEncrypted = max(letter_count, key=letter_count.get)
print(f"Most frequent letter in encrypted text in uppercase: {maxFrequentLetterUpperCaseEncrypted} ({letter_count[maxFrequentLetterUpperCaseEncrypted]} occurrences)")


maxFrequentLetterUpperCaseDecrypted = 'I' #given
alphaBetaCouples = {}

# Known values from frequency analysis
C = uppercase[maxFrequentLetterUpperCaseEncrypted]  # This is 13 for 'N' (ciphertext letter)
P = uppercase[maxFrequentLetterUpperCaseDecrypted]  # This is 8 for 'I' (plaintext letter)

# Iterate through all possible alpha values
for alpha in range(26):
    # Alpha must be coprime with 26 for the key to be valid
    if math.gcd(alpha, 26) == 1:
        # Calculate the corresponding beta for this alpha
        beta = (C - alpha * P) % 26
        alphaBetaCouples[alpha] = beta

print("Possible (alpha, beta) key pairs:")
print(alphaBetaCouples)

for alpha, beta in alphaBetaCouples.items():
    decrypted_text = Affine_Dec(word, modinv(alpha, 26), -modinv(alpha, 26)*beta) 
    # C = (alpha*P + beta) % 26  => P = (alpha_inv * (C - beta)) % 26 => P = (alpha_inv * C - alpha_inv*beta) % 26
    # in affine decryption, we use alpha_inv and -alpha_inv*beta as the new keys
    # poz = (alpha*poz+beta)%26 and we replace alpha with alpha_inv and beta with -alpha_inv*beta
    print(f"Decrypted text with alpha={alpha}, beta={beta}:\n{decrypted_text}\n")