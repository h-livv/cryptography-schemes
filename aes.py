import numpy as np

# Initial state matrix - 4x4=16 bytes with 8 bits each - Total 128 bits
A = np.zeros((4, 4, 8), dtype=int)

# Convert binary (8 bits) into a polynomial. 
# We can use binary representations of integers and use bitwise operations to carry out polynomial algebra!!
def binary_to_field(bits):
    z = 0
    for bit in bits:
        # Shift the current z left by one bit, and push existing bit to the left.
        z = (z << 1) | int(bit)
    return z


# --- HELPERS FOR EEA (input is bits for all) THIS TOOK WAYY TOO LONG ---

# Returns the degree of a polynomial.
def poly_deg(bits):

    return bits.bit_length()

# Polynomial long division
def poly_div(a, b):

    # Initializing quotient and remainder
    q, r = 0, a

    # Remainder non-zero and  deg(remainder) greater or equal to deg(divisor)
    while r != 0 and poly_deg(r) >= poly_deg(b):

        # Calculate difference in degree (how much to shift)
        shift = poly_deg(r) - poly_deg(b)

        # Update the quotient using XOR
        q ^= (1 << shift)

        # Shift the divisor and update the remainder using XOR
        r ^= (b << shift)

    return q, r

# Polynomial multiplication
def poly_mul(a, b):

    result = 0

    while b > 0:
        # Checking only the rightmost bit of b
        if b & 1 == 1:
            result ^= a

        # Shifting a to the left to move to its next power
        a <<= 1

        # Shifting b to the right to check the next bit
        b >>= 1

    '''
    For intuition

    a = (x + 1) = 011
    b = (x^2 + 1) = 101

    Itr1:
    b&1 == 1 so result = 011

    a = 110 = x^2 + x (just like multiplying x)
    b = 010

    Itr2:
    b&1 !== 1 so result still 011

    a = 1100 = x^3 + x^2
    b = 001

    Itr3:
    b&1 == 1 so result = 0011^1100 = 1111 = x^3 + x^2 + x + 1

    a = 11000 = x^4 + x^3
    b = 000

    Itr4:
    b = 0
    Terminate
    '''
        
    return result


# Extended euclidean using bit representations.
# Left-shifts increase the exponent while XORs carry out subtraction in F2.
def field_inv(z):
    if z == 0:
        return 0

    r0, r1 = 0b100011011, z
    t0, t1 = 0, 1

    while r1 != 0:
        q, r2 = poly_div(r0, r1)
        t2 = t0 ^ poly_mul(q, t1)

        r0, r1 = r1, r2
        t0, t1 = t1, t2
        
    return t0


def sub_byte(L):
    raise NotImplementedError ("TODO")



def sub_bytes(A):

    for i in range (0, 4):
        for j in range (0, 4):

            sub_byte()