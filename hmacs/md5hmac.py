import hashlib
import hmac
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives import hashes 

def sig(hfile, filename):
    pk = rsa.generate_private_key(
        65537,
        2048
    )

    with open(hfile, 'rb') as f:
        contents = f.read()

    signed = pk.sign(contents, padding.PKCS1v15(), hashes.SHA256())
    with open(filename, 'wb') as f:
        f.write(signed)

def hash(ptfile, filename, secret):
    with open(ptfile, 'r') as f:
        contents = f.read()

    with open(filename, 'w') as f:
        hash = hmac.new(secret, contents.encode(), hashlib.md5)
        f.write(hash.hexdigest())

hash('words.txt', 'hmac_md5_1.txt', b'secretkey123')
hash('morewords.txt', 'hmac_md5_2.txt', b'secretkey123')
hash('morewords.txt', 'hmac_md5_3.txt', b'thisisalongsecret-keephiddenfromothers')

sig('hmac_md5_1.txt', 'signed_md5_1.txt')
sig('hmac_md5_2.txt', 'signed_md5_2.txt')