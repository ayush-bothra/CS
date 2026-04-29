#!/bin/bash

K=00112233445566778899aabbccddeeff
iv=01020304050607080910111213141516

for file in c_*.bin; do
	enctype=${file:2:3}
	echo "$enctype"
	if [ $enctype == "ecb" ]; then
		openssl enc -aes-128-$enctype -d -in $file -out dec_$enctype.bin -K $K
	else
		openssl enc -aes-128-$enctype -d -in $file -out dec_$enctype.bin -K $K -iv $iv
	fi
done
