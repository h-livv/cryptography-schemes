# Cryptography Schemes

Cryptography algorithms implemented from scratch to learn the math behind them.
> For learning only. Not for real-world security.

## Contents

- **RSA** (`rsa/`)
  - Extended Euclidean algorithm
  - Modular inverse (private exponent `d`)
  - Modular exponentiation by repeated squaring

- **AES-128** (`aes/`)
  - Galois Field $\text{GF}(2^8)$ arithmetic via bitwise polynomial operations
  - S-box computed using Extended Euclidean algorithm + affine transformation
  - Full 10-round encryption pipeline (`SubBytes`, `ShiftRows`, `MixColumns`, `AddRoundKey`, and `KeyExpansion`)
  - Verified against official NIST FIPS-197 test vectors

## Run

Requires Python 3 and `numpy` (for AES):

```sh
pip install numpy
python3 rsa/main.py
python3 aes/main.py
```

## Possible plans

- AES decryption
- Lattice-based cryptography exploration
- Port the implementations to C++
