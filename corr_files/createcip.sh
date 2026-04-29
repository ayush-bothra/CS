#!/bin/bash

pt="$1"
K=00112233445566778899aabbccddeeff
iv=01020304050607080910111213141516

openssl enc -aes-128-ecb -in $pt -out c_ecb.bin -K $K

for enctype in cbc cfb ofb; do
	openssl enc -aes-128-$enctype -in $pt -out c_$enctype.bin -K $K -iv $iv
done

cp *.bin archives
