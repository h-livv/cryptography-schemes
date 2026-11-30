# Euclidean algorithm
def euclidean(a, b):
    equations = []

    while b != 0:
        q = a // b
        r = a % b

        equations.append((a, b, q, r))

        a, b = b, r

    return a, equations


# Extended euclidean
def extended_euclidean(a, b):
    gcd, equations = euclidean(a, b)

    if a == b:
        return gcd, 1, 0

    coefficients = {gcd: 1}

    for A, B, q, r in reversed(equations):
        if r == 0 or r not in coefficients:
            continue

        k = coefficients.pop(r)

        coefficients[A] = coefficients.get(A, 0) + k
        coefficients[B] = coefficients.get(B, 0) - k * q

    x = coefficients.get(a, 0)
    y = coefficients.get(b, 0)

    return gcd, x, y


# Mod inverse to find d
def modular_inverse(e, phi):
    gcd, x, y = extended_euclidean(e, phi)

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


def is_gcd_one(a, b):
    gcd, _ = euclidean(a, b)
    return gcd == 1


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
