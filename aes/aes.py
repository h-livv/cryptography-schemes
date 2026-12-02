import numpy as np
from gf_math import field_inv, field_mul

# ----- SUBBYTES -----

# Affine constant
c = 0b01100011

# Input is an integer
def sub_byte(byte):

    # Apply the field inverse
    inv = field_inv(int(byte))

    result = 0

    # To access bit at index k: bit_k = (x >> k) & 1
    for i in range(8):
        a_i = (inv >> i) & 1
        a_i4 = (inv >> (i + 4) % 8) & 1
        a_i5 = (inv >> (i + 5) % 8) & 1
        a_i6 = (inv >> (i + 6) % 8) & 1
        a_i7 = (inv >> (i + 7) % 8) & 1
        c_i = (c >> i) & 1

        b_i = a_i^a_i4^a_i5^a_i6^a_i7^c_i

        result |= (b_i << i)

    return result

def sub_bytes(A):

    A = A.copy()

    for i in range (0, 4):
        for j in range (0, 4):

            A[i][j] = sub_byte(A[i][j])

    return A


# ----- ADDROUNDKEY -----

def add_round_key(A, r_k):

    return A ^ r_k


# ----- SHIFTROWS ------

def shift_rows(A):

    for i in range(4):
        A[i] = np.roll(A[i], -i)

    return A

# ----- MIXCOLUMNS -----

def mix_columns(A):

    A = A.copy()

    for i in range(4):
        c = A[:, i]

        u_0 = field_mul(0b00000010, c[0]) ^ field_mul(0b00000011, c[1]) ^ c[2] ^ c[3]
        u_1 = field_mul(0b00000010, c[1]) ^ field_mul(0b00000011, c[2]) ^ c[3] ^ c[0]
        u_2 = field_mul(0b00000010, c[2]) ^ field_mul(0b00000011, c[3]) ^ c[0] ^ c[1]
        u_3 = field_mul(0b00000010, c[3]) ^ field_mul(0b00000011, c[0]) ^ c[1] ^ c[2]

        A[:, i] = [u_0, u_1, u_2, u_3]

    return A


# ----- KEYEXPANSION -----

def rotword(w):

    return np.roll(w, -1)


def subword(w):

    for i in range(4):
        w[i] = sub_byte(w[i])

    return w

RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]

def key_expansion(A):

    # A is 4x44

    for i in range(4, 44):

        if i%4 !=0:
            A[:, i] = A[:, i-4]^A[:, i-1]

        elif i%4 == 0:
            temp = subword(rotword(A[:, i - 1].copy()))
            temp[0] ^= RCON[(i // 4) - 1]
            A[:, i] = A[:, i - 4] ^ temp

    return A


