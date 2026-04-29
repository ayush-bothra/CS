from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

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

with open('msg.txt', 'rb') as f:
    message = f.read()

ciptext = pubk.encrypt(message, rsa_padding)

decrypted = pk.decrypt(ciptext, rsa_padding)

with open('decrypted.txt', 'wb') as f:
    f.write(decrypted)

print(f"similarity value: {message == decrypted}")