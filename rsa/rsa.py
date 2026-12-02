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