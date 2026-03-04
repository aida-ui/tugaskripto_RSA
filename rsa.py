
# 1. Fungsi Mencari GCD (FPB)
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# 2. Extended Euclidean Algorithm
def extended_euclidean(a, b):
    if a == 0:
        return b, 0, 1
    gcd_value, x1, y1 = extended_euclidean(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_value, x, y

# 3. Mencari Modular Inverse
def modular_inverse(e, phi):
    gcd_value, x, y = extended_euclidean(e, phi)
    if gcd_value != 1:
        return None
    return x % phi

# 4. Modular Exponentiation (Cepat)
def modular_exponentiation(base, exponent, modulus):
    result = 1
    base = base % modulus

    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus

        exponent = exponent // 2
        base = (base * base) % modulus

    return result

# MAIN PROGRAM

print
p = 61
q = 53

print("Bilangan prima p =", p)
print("Bilangan prima q =", q)

n = p * q
print("Nilai n =", n)

phi = (p - 1) * (q - 1)
print("Nilai phi(n) =", phi)

e = 17
print("Nilai e =", e)

d = modular_inverse(e, phi)
print("Nilai d =", d)

print("\nPublic Key  :", (e, n))
print("Private Key :", (d, n))

# PROSES ENKRIPSI

print("\n===== PROSES ENKRIPSI =====")

plaintext = 65
print("Plaintext =", plaintext)

ciphertext = modular_exponentiation(plaintext, e, n)
print("Ciphertext =", ciphertext)

# PROSES DEKRIPSI

print("\n===== PROSES DEKRIPSI =====")

decrypted_text = modular_exponentiation(ciphertext, d, n)
print("Hasil Dekripsi =", decrypted_text)

if decrypted_text == plaintext:
    print("\nStatus: Dekripsi Berhasil!")
else:
    print("\nStatus: Dekripsi Gagal!")