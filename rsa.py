# --- CORE MATH FUNCTIONS ---

# Extended euclidean - returns gcd of two numbers as well as x,y such that ax + by = gcd(a,b)
def extended_euclidean(a, b):
    if b == 0:
        return a, 1, 0

    orig_a, orig_b = a, b
    x0, x1 = 1, 0

    while b != 0:
        q, a, b = a // b, b, a % b
        x0, x1 = x1, x0 - q * x1

    y = (a - orig_a * x0) // orig_b

    return a, x0, y


# Mod inverse to find d
def modular_inverse(e, phi):
    gcd, x, _ = extended_euclidean(e, phi)

    if gcd != 1:
        raise ValueError("Inverse does not exist")

    return x % phi

# Mod exponentiation for encryption and decryption (repeated squaring)
def modular_exponentiation(base, exponent, modulus):
    result = 1
    base = base % modulus

    while exponent > 0:

        if exponent % 2 == 1:
            result = (result * base) % modulus

        base = (base * base) % modulus
        exponent = exponent // 2

    return result


# --- STRING CONVERSION FUNCTIONS ---

def text_to_int(text: str) -> int:

    text_bytes = text.encode("utf-8")
    return int.from_bytes(text_bytes, byteorder="big")


def int_to_text(number: int) -> str:

    byte_length = (number.bit_length() + 7) // 8
    text_bytes = number.to_bytes(byte_length, byteorder="big")
    return text_bytes.decode("utf-8")


# --- ENCRYPTION AND DECRYPTION ---

# Encryption
def encryption(m, e, N):

    return modular_exponentiation(text_to_int(m), e, N)

# Decryption
def decryption(c, d, N):

    return int_to_text(modular_exponentiation(c, d, N))


# ---- KEY GEN ---

# Large RSA primes and standard public exponent

p = 148995744629606163053441157102603686428499783686103817211601549589697004922936749358405127495923306038722297592675661311496932746777637112307192739809296358990638556259050300774619558153138845593349461329629325639869756389812226450098787539948518067550672284775324421918165780348474737206453164859288978795929

q = 145884999390518197386362309747538647150672416952446484976439969524108960059987854541219007909909870924044159626202314760322750989625664775054317248339793320259284249689799871815552642268045683409145600814163492144277144324322437207586604552848796094015093828621103648466319974687098867532080158018370370815913


N = p*q
phi = (p-1)*(q-1)

e = 65537
d = modular_inverse(e, phi)


# --- RUN ---

# Message
m = "Hello! This is sensitive information."

# Cipher
c = encryption(m, e, N)

# Decrypted
f = decryption(c, d, N)


print(f"Original:  {m}")
print(f"Cipher:    {c}")
print(f"Decrypted: {f}")
assert m == f
