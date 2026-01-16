# use "pip install sympy" if pyprimes is not installed
# use "pip install pycryptodome" if pycryptodome is not installed
import random
import sympy
import warnings
from Crypto.Hash import SHA3_256
from Crypto.Hash import SHAKE128

def egcd(a, b):
    x,y, u,v = 0,1, 1,0
    while a != 0:
        q, r = b//a, b%a
        m, n = x-u*q, y-v*q
        b,a, x,y, u,v = a,r, u,v, m,n
    gcd = b
    return gcd, x, y

def modinv(a, m):
    if a < 0:
        a = a+m
    gcd, x, y = egcd(a, m)
    if gcd != 1:
        return None  # modular inverse does not exist
    else:
        return x % m
    
def random_prime(bitsize):
    warnings.simplefilter('ignore')
    chck = False
    while chck == False:
        p = random.randrange(2**(bitsize-1), 2**bitsize-1)
        chck = sympy.isprime(p)
    warnings.simplefilter('default')    
    return p

def large_DL_Prime(q, bitsize):
    warnings.simplefilter('ignore')
    chck = False
    while chck == False:
        k = random.randrange(2**(bitsize-1), 2**bitsize-1)
        p = k*q+1
        chck = sympy.isprime(p)
    warnings.simplefilter('default')    
    return p

def Param_Generator(qsize, psize):
    q = random_prime(qsize)
    p = large_DL_Prime(q, psize-qsize)
    tmp = (p-1)//q
    g = 1
    while g == 1:
        alpha = random.randrange(1, p)
        g = pow(alpha, tmp, p)
    return q, p, g

# Generating private-public key pair
def Key_Gen(q, p, g):
    s = random.randint(1, q) # private key
    h = pow(g, s, p)         # public key
    return s, h

# Signature generation
def Sig_Gen(message, a, k, q, p, g):
    shake = SHAKE128.new(message)
    h = int.from_bytes(shake.read(q.bit_length()//8), byteorder='big')
    r = pow(g, k, p)%q
    s = (modinv(k, q)*(h+a*r))%q
    return r, s

# Signature verification
def Sig_Ver(message, r, s, beta, q, p, g):
    shake = SHAKE128.new(message)
    h = int.from_bytes(shake.read(q.bit_length()//8), byteorder='big')
    u1 = (modinv(s, q)*h)%q
    u2 = (modinv(s, q)*r)%q
    v1 = (pow(g, u1, p)*pow(beta, u2, p)%p)%q

    if v1 == r:
        return True
    else:
        return False

q = 14778880444775264052626808003647359865821865402170710810935202461593 
p = 15232652113907814000304193700136691438206780344011163037317870744148400866435286631244426837055788046307699035615689632814564317452634669446892893815235784150831145618048319612940657750365790394844036468803493307141004625092595860127838445335135648897893500702747510539293874536731624047065252890844733598646341340722769309084473585403528961891624879655078706867764876360426691203544290043084735752381264134147658866476262930494280548201673905853435481344595763451412131787053810549826046523497236665100674971052150902681380984716345690902845893386645484415821693431600670051108269181759134946167970909266893456444543 
g = 454785868608301372995772915919210944869155881428805111638229275924506242364145420128647764470929459341261997150412901721543907766566334906925412841153016470960374535385877651528794613362724806226015049681503729292662370506738112328699295179134294425082848504233976688849867630143620967672367431483647163674059099822190891978072758584903497416933148149502715561630528726836098935962064124247374128081614569170201159878154509644010828889380563229570111066545361433233145778615763279942123475783437839220965988801768057858221685555133361745210055124430064014171550927810561124423808032633231939713146829161531490768550 
beta =14976459896299698413692788513175065280167693443937321931023108790478960202579194444029708827094365983950288680679279916329199604491902056920268835647373373197425536482601526451542777045324673583573468098687861652153467632599174326470689142986094293949177599780712276259246205124856770412285222979101048692151061079953220559597308087899904267828523263812788405875137060741308651274719123460118918612106164336388886238052365984400921790477709447204274845767869326588922153983344020965882468854806936800111266358763918276022226881314897964014534513397405796366242791099467443911184948374497974468563786701057749698000704 

message1 = b'Nature is inside art as its content, not outside as its model.'
r1 = 3345543453208492251976254681948187951097916491272277637069189824677
s1 = 1649930063508834982391457565203191169529860189022885038431994877766
message2 = b'History as a screen to conceal the workings of the apocalypse.'
r2 = 3706580807105570490917401957322809315110865693529175721440218637009
s2 = 6582945415606380067714123938328679136629411291518137737021435283321

shake1 = SHAKE128.new(message1)
h1 = int.from_bytes(shake1.read(q.bit_length()//8), byteorder='big') # hash of message1

shake2 = SHAKE128.new(message2)
h2 = int.from_bytes(shake2.read(q.bit_length()//8), byteorder='big') # hash of message2

for x in range(1, q):
    # alpha = (s1*h2 - x*s2*h1) * (x*s2*r1 - s1*r2)^-1  (mod q)
    numerator = (s1 * h2 - x * s2 * h1) % q
    denominator = (x * s2 * r1 - s1 * r2) % q
    
    denom_inv = modinv(denominator, q)
        
    alpha_candidate = (numerator * denom_inv) % q # possible private key
    
    if pow(g, alpha_candidate, p) == beta: # check if it matches public key
        print(f"Found Multiplier x: {x}")
        print(f"Found Private Key alpha: {alpha_candidate}")
        exit(0)
