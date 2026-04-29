import os
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
# use cryptography.hazmat.decrepit.ciphers.modes.CFB for CFB 
# (if it doesnt work or gives a warning) 
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

with open('IV.bin', 'wb') as f:
    f.write(b'\x00'*16)

rsa_padding = padding.OAEP(
    mgf=padding.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None
)


with open('pubk.pem', 'rb') as f:
    contents = f.read()
    pubk = serialization.load_pem_public_key(
        contents
    )

with open('pk.pem', 'rb') as f:
    contents = f.read()
    pk = serialization.load_pem_private_key(
        contents,
        password=None
    )

with open('aesk.bin', 'rb') as f:
    aesk = f.read()

with open('msg.txt', 'rb') as f:
    message = f.read()


with open('IV.bin', 'rb') as f:
    iv = f.read()

enc_aesk = pubk.encrypt(aesk, rsa_padding)

cipher = Cipher(algorithms.AES(aesk), modes.CFB(iv))
enc = cipher.encryptor()
ciptext = enc.update(message) + enc.finalize()

dec_aesk = pk.decrypt(enc_aesk, rsa_padding)
decipher = Cipher(algorithms.AES(dec_aesk), modes.CFB(iv))
dec = decipher.decryptor()
decrypted = dec.update(ciptext) + dec.finalize()

with open('decrypted_aes.txt', 'wb') as f:
    f.write(decrypted)

print(f"similarity value: {message == decrypted}")