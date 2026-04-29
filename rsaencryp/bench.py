from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import time

rsa_padding = padding.OAEP(
    mgf=padding.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None
)

with open('msg.txt', 'rb') as f:
    content = f.read()

with open('aesk.bin', 'rb') as f:
    aescontent = f.read()

with open('pk.pem', 'r') as f:
    private_k = f.read()
    pk_obj = serialization.load_pem_private_key(
        private_k.encode(),
        password=None
    )

with open('pubk.pem', 'r') as f:
    public_k = f.read()
    pubk_obj = serialization.load_pem_public_key(
        public_k.encode(),
    )

iterations = 5000

start_time = time.perf_counter()

for _ in range(iterations):
    ciptext = pubk_obj.encrypt(content, rsa_padding)

stop_time = time.perf_counter()
rsaenc_time = stop_time - start_time

start_time = time.perf_counter()

for _ in range(iterations):
    pk_obj.decrypt(ciptext, rsa_padding)

stop_time = time.perf_counter()
rsadec_time = stop_time - start_time

start_time = time.perf_counter()

iv = b'\x00' * 16

cipher = Cipher(algorithms.AES(aescontent), modes.CBC(iv))

for _ in range(iterations):
    enc = cipher.encryptor()
    cip = enc.update(content) + enc.finalize()

stop_time = time.perf_counter()
aesenc_time = stop_time - start_time

print(f"RSA enc: {rsadec_time}, RSA dec: {rsaenc_time}, AES enc: {aesenc_time}")
