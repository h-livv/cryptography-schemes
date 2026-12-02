import numpy as np
from aes import sub_bytes, shift_rows, mix_columns, add_round_key, key_expansion


def hex_to_state(hex_str):

    byte_list = list(bytes.fromhex(hex_str))
    return np.array(byte_list, dtype=int).reshape((4, 4), order="F")


def state_to_hex(state):
    
    return "".join(f"{b:02x}" for b in state.flatten(order="F"))


# 16-byte plaintext and 16-byte key (NIST official)
pt_hex = "3243f6a8885a308d313198a2e0370734"
key_hex = "2b7e151628aed2a6abf7158809cf4f3c"

state = hex_to_state(pt_hex)
key = hex_to_state(key_hex)

# Build the 4x44 key schedule matrix W
W = np.zeros((4, 44), dtype=int)
W[:, :4] = key
W = key_expansion(W)

# Initial Round (Round 0)
state = add_round_key(state, W[:, 0:4])

# Rounds 1 to 9
for r in range(1, 10):
    state = sub_bytes(state)
    state = shift_rows(state)
    state = mix_columns(state)
    state = add_round_key(state, W[:, 4*r : 4*(r + 1)])

# Final Round (Round 10 - no MixColumns)
state = sub_bytes(state)
state = shift_rows(state)
state = add_round_key(state, W[:, 40:44])


print("Original:", pt_hex)
ciphertext_hex = state_to_hex(state)
print("Ciphertext:", ciphertext_hex)

assert ciphertext_hex == "3925841d02dc09fbdc118597196a0b32"
