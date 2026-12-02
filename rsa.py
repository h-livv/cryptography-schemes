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


# Key gen
p = 17
q = 19

N = p*q
phi = (p-1)*(q-1)

e = 5
d = modular_inverse(e, phi)

# Encryption
def encryption(m, e, N):
    return modular_exponentiation(m, e, N)

# Decryption
def decryption(c, d, N):
    return modular_exponentiation(c, d, N)

m = 0b10010111

c = encryption(m, e, N)
f = decryption(c, d, N)


print(f"Public key: {(N, e)}")
print(f"Private key: {(N, d)}")

print(f"Original message: {m}")
print(f"Cipher: {c}")
print(f"Decrypted message: {f}")
print(f"Binary message: {bin(f)}")

assert m == f
