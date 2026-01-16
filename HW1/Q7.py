import re
def index_of_coincidence(s):
    n = len(s)
    freq = [s.count(chr(c + 65)) for c in range(26)] # frequency of A-Z
    ic = 0 # initialize index of coincidence
    if (n > 1): # avoid division by zero
        ic = sum(f * (f - 1) for f in freq) / (n * (n - 1)) # IC formula
    return ic

def chi_squared(subcipher):
    """Return (best_shift, best_score) for this subcipher using chi^2 test"""
    n = len(subcipher)
    best_shift, best_chi = 0, float('inf') # initialize best chi² to infinity
    for shift in range(26):
        # decrypt with this shift
        decrypted = [(ord(c) - 65 - shift) % 26 for c in subcipher] # 0-25 range
        # compute chi² statistic
        counts = [0]*26
        for d in decrypted:
            counts[d] += 1
        chi = 0.0
        for i in range(26):
            exp = english_freq[ALPH[i]] * n # expected count
            if exp > 0:
                chi += ((counts[i] - exp) ** 2) / exp # chi² formula
        if chi < best_chi: # update best if this is lower
            best_chi, best_shift = chi, shift
    return best_shift, best_chi

# You can use the the following variables for encoding and decoding of English letters    
english_freq = {'A': 0.08167, 'B': 0.01492, 'C': 0.02782, 'D': 0.04253, 'E': 0.12702,
                'F': 0.02228, 'G': 0.02015, 'H': 0.06094, 'I': 0.06966, 'J': 0.00153,
                'K': 0.00772, 'L': 0.04025, 'M': 0.02406, 'N': 0.06749, 'O': 0.07507,
                'P': 0.01929, 'Q': 0.00095, 'R': 0.05987, 'S': 0.06327, 'T': 0.09056,
                'U': 0.02758, 'V': 0.00978, 'W': 0.02360, 'X': 0.00150, 'Y': 0.01974,
                'Z': 0.00074}

textPath = 'vigenereText.txt'

# Read the text from the file
# You should enter the folder HW1 from File Explorer of VS Code,
# so that you won't have to provide the full path of the file
with open(textPath, 'r') as file:
    text = file.read()

clean_text = re.sub(r'[^A-Za-z]', '', text)  
# keep only letters to detect coincidences, as non-letter characters are irrelevant in encryption
clean_text = clean_text.upper()
coincidences = []
max_possible_key_length = len(text)

for shift in range(1, max_possible_key_length + 1):
    count = 0
    for i in range(len(clean_text) - shift): # only compare over the overlapping part
        if clean_text[i] == clean_text[i + shift]: # check for coincidence at this shift
            count += 1 # increment count if coincidence found
            
    coincidences.append(count) # store count for this shift (index 0 corresponds to shift 1)
coincidences_with_lengths = list(enumerate(coincidences, start=1)) # (shift, count) pairs

# Sort by coincidence count (descending)
sorted_coincidences = sorted(coincidences_with_lengths, key=lambda x: x[1], reverse=True)

# Print top 5 key lengths
print("\nTop 5 key length candidates by coincidence count:")
for rank, (shift, count) in enumerate(sorted_coincidences[:5], start=1): 
    print(f"{rank}. Key length = {shift}, coincidences = {count}")

for k in [shift for shift, count in sorted_coincidences[:5]]: # analyze top 5 candidates further for the index of coincidence
    parts = [clean_text[i::k] for i in range(k)]
    ic_avg = sum(index_of_coincidence(p) for p in parts) / k
    print(f"k={k}: average IC={ic_avg:.4f}")
    
# by the results printed (number of coincidences and index of coincidences), we can choose k=10 as the most probable key length

keyLength = 10
subCiphers = [clean_text[i::keyLength] for i in range(keyLength)] # split into subciphers
ALPH = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' # alphabet for reference

# find the best shift for each subcipher
key_shifts = []
for i, sub in enumerate(subCiphers):
    best_shift, chi_val = chi_squared(sub) # get best shift using chi² test
    key_shifts.append(best_shift)
    print(f"Column {i+1}: best shift = {best_shift:2d} ({ALPH[best_shift]}), chi²={chi_val:.2f}")

# Build key letters (A=0 means key letter A, 1→B, etc.)
key = ''.join(ALPH[s] for s in key_shifts)
print(f"\nEstimated key (length={keyLength}): {key}\n")

# decrypt the entire ciphertext using the discovered key
decrypted = []
j = 0 # index for key shifts
for ch in text:
    if ch.isalpha(): # only decrypt letters
        is_upper = ch.isupper() # remember case
        c = ord(ch.upper()) - 65 # convert to 0-25 range
        shift = key_shifts[j % keyLength] # get corresponding key shift
        p = (c - shift) % 26 # decrypt by formula
        new_ch = chr(p + 65) # convert back to character
        decrypted.append(new_ch if is_upper else new_ch.lower())
        j += 1 # increment key index only for letters
    else:
        decrypted.append(ch)
print("Decrypted text:\n")
print(''.join(decrypted))