import hashlib, time, itertools

def digest(data):
    return hashlib.md5(data).hexdigest()[:4]

def run_attack(target, variants):
    with open(target, 'rb') as f:
        targetbin = digest(f.read())
    
    print(f"Target: {targetbin}\n{'Trial':<8} | {'Attempts:<10'} | {'Time'}")

    for i, variant in enumerate(variants, 1):
        with open(variant, 'r') as f:
            words = f.read().split() # removing spaces
        
        start = time.perf_counter()
        # pair all words with spaces (except for last)
        options = [[(w, " "), (w, "  ")] for w in words[:-1]]

        for attempt, combo in enumerate(itertools.product(*options)):
            candidate = "".join([part for pair in combo for part in pair]) + words[-1]

            if digest(candidate.encode()) == targetbin:
                stop = time.perf_counter()
                print(f"{i:<8} | {attempt:<10} | {stop-start:.4f}s")
                with open(f"doc_{i}_broken.txt", 'w') as f:
                    f.write(candidate)
                break
        else:
            print(f"{i:<8} | FAILED")
        

run_attack("doc1.txt", [f"doc2_{i}.txt" for i in range(1, 5)])