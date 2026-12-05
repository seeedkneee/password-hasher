#This is a password hasher -  Turns passwords to gibberish for storage incase of any attacks on a database the attackers will only obtain gibberish which might not be useful
import hashlib
import secrets
import hmac
def hash_password(password):
    password = password.encode("utf-8")
    salt = secrets.token_bytes(16)
    result = hashlib.scrypt(password, salt=salt, n=2**14, r=8, p=1)

    return f"scrypt${salt.hex()}${result.hex()}"

result = hash_password("hash1234567")
print(result)

result2 = hash_password("hash1234567")
print(result2)

def verify_password(plaintext, hashstring):
    parts = hashstring.split("$")
    algorithim, salt, hash = parts

    real_bytes = bytes.fromhex(salt)

    plaintext_bytes = plaintext.encode("utf-8")

    new_hash = hashlib.scrypt(plaintext_bytes, salt=real_bytes, n=2**14, r=8, p=1)


    new_hash_hex = new_hash.hex()

    return hmac.compare_digest(new_hash_hex, hash)
result3 = hash_password("123456dddd")
print(result3)

passwor_verification = verify_password("123456dddd", result3)
print(passwor_verification)

wrong_password = verify_password("649655464", result3)
print(wrong_password)