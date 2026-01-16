turkish_alphabet ={'A':0, 'B':1, 'C':2, 'Ç':3, 'D':4, 'E':5, 'F':6, 'G':7, 'Ğ':8, 'H':9, 'I':10,
         'İ': 11, 'J':12, 'K':13, 'L':14, 'M':15, 'N':16, 'O':17, 'Ö':18, 'P':19, 
         'R':20, 'S':21,  'Ş':22, 'T':23, 'U':24, 'Ü':25, 'V':26, 'Y':27,
         'Z':28}

inv_turkish_alphabet = {0:'A', 1:'B', 2:'C', 3:'Ç', 4:'D', 5:'E', 6:'F', 7:'G', 8:'Ğ', 9:'H',
              10:'I', 11:'İ', 12:'J', 13:'K', 14:'L', 15:'M', 16:'N', 17:'O', 18:'Ö',
              19:'P', 20:'R', 21:'S',  22:'Ş', 23:'T', 24:'U', 25:'Ü', 26:'V',
              27:'Y', 28:'Z'}

word = "TPE"
for i in range(len(turkish_alphabet)): 
    #brute-force all possible beta keys by shifting letters starting from 0 to 28, which is the last character index in Turkish alphabet
    #at index 29, it wraps around to index 0
    encrypted = ''
    for letter in word: #for each letter in the word, shift it by i positions
        poz = turkish_alphabet[letter]
        poz = (poz + i) % 29 #wrap around using modulo 29, since there are 29 letters in Turkish alphabet
        encrypted += inv_turkish_alphabet[poz] #get the letter corresponding to the new position and append to encrypted string
    print(f"Key beta={i} gives ciphertext: {encrypted}") #print the result for each beta key