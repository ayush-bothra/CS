#!/bin/bash

text="$1"
echo "contains the comparisions" > cmpfile.txt
echo "$text"

for file in dec_*.bin; do
	echo "" >> cmpfile.txt
	echo "$file" >> cmpfile.txt
	cmp -l $text $file >> cmpfile.txt
	echo "" >> cmpfile.txt
done
