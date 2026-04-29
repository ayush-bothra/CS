""" 1. Find factors of each interval number
    2. Sort them in reverse order
    3. find the freq probablities of the text chars
    4. know the std english freqs
"""


def get_num_factors(number):
    factors = []
    for i in range(2, number+1):
        if number % i == 0:
            factors.append(i)
    return factors

def probable_k_len(file):
    factor_count = {}

    with open(file, "r") as f:
        lines = f.readlines()

    for i in range(1, len(lines), 2):
        line = lines[i].strip()
    
    factors = get_num_factors(int(line))
    for fact in factors:
        if 3 <= fact <= 20:
            factor_count[fact] = factor_count.get(fact, 0) + 1
    
    sorted_factors = sorted(factor_count.items(), 
                            key=lambda x: x[1], reverse=True)
    return sorted_factors

def get_freq_prob(text):
    freq = [0]*26
    total = 0

    for char in text:
        index = ord(char) - ord('A')
        freq[index] += 1
        total += 1
    
    if total == 0: return freq
    return [freq[i]/total for i in range(len(freq))]

def get_eng_freqs():
    return [
    0.0817, 0.0149, 0.0278, 0.0425, 0.1270, 0.0223, 0.0202,
    0.0609, 0.0697, 0.0015, 0.0077, 0.0403, 0.0241, 0.0675,
    0.0751, 0.0193, 0.0009, 0.0599, 0.0633, 0.0906, 0.0276,
    0.0098, 0.0236, 0.0015, 0.0197, 0.0007
    ]

def solve_vignere(ciptxt, keylen):
    """ here we are trying to find a key
    1. get the eng_freq_probs
    2. put the entire text in cols of the form:
        col1   col2 ....  col(keylen)
        txt[0] txt[1] ... txt[keylen]
        txt[k+1] ...
    3. for eac col:
        get the col_frq_prob
        find the best shift (1 to 26) ->
            this gives the indx of the key_char
            for that col
        put the key_char in possible_k
    return possible_k
    """
    eng_freqs = get_eng_freqs()
    cols = ['' for i in range(keylen)]

    for i, c in enumerate(ciptxt):
        if c.isalpha():
            cols[i % keylen] += c

    possible_k = ""
    for col in cols:
        col_freq_prob = get_freq_prob(col)
        best_shift = 0
        min_diff = float('inf')

        for shift in range(26):
            diff = 0
            for i in range(26):
                std_idx = i
                shift_idx = (i + shift) % 26
                diff += abs(eng_freqs[std_idx] - col_freq_prob[shift_idx])

            if diff < min_diff:
                min_diff = diff
                best_shift = shift
        possible_k += chr(ord('A') + best_shift)

    return possible_k

def decrypt(ciptext, key):
    """ over here we are performing the
        cip -> plain calc using:
            plain = cip - key
        all are indices first, conversion
        to chars in the end
    """
    plaintxt = []
    key = key.upper()
    keylen = len(key)
    keyidx = [ord(c) - ord('A') for c in key] 

    alpha_idx = 0

    for c in ciptext:
        if c.isalpha():
            c_idx = ord(c.upper()) - ord('A')
            k_idx = keyidx[alpha_idx % keylen]
            p_idx = (c_idx - k_idx) % 26
            plaintxt.append(chr(ord('A') + p_idx))
            alpha_idx += 1
    return "".join(plaintxt)


if __name__ == "__main__":
    """1. find the 5 prob keys
        2. read the ciptext
        3. use the 5 keys to decrypt it
    """
    res = probable_k_len("interval.txt")
    print("Likely Key Lengths (Factor: Frequency):")
    for length, count in res[:5]:
        print(f"{length}: {count}")

    with open("mogambo.txt", 'r') as f:
        content = f.read().strip()
        content = "".join(content.split())

    for kl, _ in res[:5]:
        keylen = kl
        key = solve_vignere(content, keylen)
        print('-'*10, f"key: {key}", '-'*10)
        print(decrypt(content, key))
