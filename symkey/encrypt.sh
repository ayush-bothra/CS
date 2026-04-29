#!/bin/bash

# Assign arguments to readable variables
img="$1"
enctype="$2"

# 1. Slicing the file (Use > to save to a file)
head -c 54 "$img" > h.bin
tail -c +55 "$img" > b.bin

# 2. Encryption Logic
# Note: ECB doesn't use -iv. Other modes (cbc, cfb) do.
if [ "$enctype" == "ecb" ]; then
    openssl enc "-aes-128-$enctype" -e -in b.bin -out b_e.bin \
            -K 00112233445566778899aabbccddeeff
else
    # Non-ECB modes need the -iv flag
    openssl enc "-aes-128-$enctype" -e -in b.bin -out b_e.bin \
            -K 00112233445566778899aabbccddeeff \
            -iv 01020304050607080910111213141516
fi

# 3. Reassembly
cat h.bin b_e.bin > "final_$enctype.bmp"

echo "Created final_$enctype.bmp"


