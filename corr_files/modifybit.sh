#!/bin/bash

for file in c_*.bin; do
	hex=$(od -An -j 54 -N 1 -t x1 "$file" | tr -d ' ')
	dec=$(( 0x$hex ))
	corr=$(( dec ^ 0x80 ))
	new_hex=$(printf "%02x" $corr)
	printf "\\x$new_hex" | dd of="$file" bs=1 seek=54 conv=notrunc status=none
done
