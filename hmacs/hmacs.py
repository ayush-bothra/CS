import hashlib

def hash(ptfile, filename, hash_obj):
    with open(ptfile, 'r') as f:
        contents = f.read()

    with open(filename, 'wb') as f:
        hash_obj.update(contents.encode())
        f.write(hash_obj.digest())

def comp_hash(hash1, hash2):
    with open(hash1, 'rb') as f:
        h1 = bytearray(f.read())
    
    with open(hash2, 'rb') as f:
        h2 = bytearray(f.read())
    matches = 0
    for b1, b2 in zip(h1, h2):
        if b1 == b2:
            matches += 1
    
    return matches, len(h1)

hash('words.txt', 'h1_sha256.txt', hashlib.sha256())
hash('words.txt', 'h1_sha1.txt', hashlib.sha1())
hash('words.txt', 'h1_md5.txt', hashlib.md5())

with open('modifiedwords.txt', 'w') as f:
    with open('words.txt', 'r') as p:
        contents = p.read()
    bytedata = bytearray(contents.encode())
    bytedata[0] ^= 0x01
    f.write(bytedata.decode())

hash('modifiedwords.txt', 'mod_h1_sha256.txt', hashlib.sha256())
hash('modifiedwords.txt', 'mod_h1_sha1.txt', hashlib.sha1())
hash('modifiedwords.txt', 'mod_h1_md5.txt', hashlib.md5())

for file in ["h1_sha1.txt", "h1_sha256.txt", "h1_md5.txt"]:
    hash1 = file
    hash2 = "mod_"+file
    matches, length = comp_hash(hash1, hash2)

    print(f"percent match: {matches / length}, {matches} bytes matched")