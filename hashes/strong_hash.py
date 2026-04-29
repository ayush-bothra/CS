import hashlib, time, itertools
from collections import defaultdict

def digest(data):
    return hashlib.md5(data).hexdigest()[:4]

def variant_gen(variant):
    words = variant.split()
    options = [[(w, " "), (w, "  ")] for w in words[:-1]]

    for option in itertools.product(*options):
        yield "".join([part for pair in option for part in pair]) + words[-1]

def run_attack(target, variants, poolsizes):
    with open(target, 'r') as f:
        targetfile = f.read()
        targetbin = digest(targetfile.encode())
    
    print(f"Target: {targetbin}\n{'Trial':<8} | {'Attempts':<10} | {'Time'}")

    doc1_variants = variant_gen(targetfile)
    max_pool = [digest(v.encode()) for v in doc1_variants]

    stats = defaultdict(lambda: {"attempts": 0, "time": 0.0, "count": 0})

    for i, variant in enumerate(variants, 1):
        with open(variant, 'r') as f:
            words = f.read()
        
        print(f"\n--- Trial {i}: {variant} ---")
        print(f"{'Pool Size':<12} | {'Attempts':<12} | {'Time (s)'}")
        print("-" * 40)

        for size in poolsizes:
            doc1_pool = set(max_pool[:size])
            start = time.perf_counter()

            for attempts, variant in enumerate(variant_gen(words), 1):
                if digest(variant.encode()) in doc1_pool:
                    stop = time.perf_counter()
                    elapsed = stop - start
                    print(f"{size:<12} | {attempts:<12} | {elapsed:.4f}")
                    
                    stats[size]["attempts"] += attempts
                    stats[size]["time"] += elapsed
                    stats[size]["count"] += 1
                    break
            else:
                print(f"{size:<8} | FAILED")
        
    print("\n" + "="*45 + "\nAVERAGES OVER TRIALS\n" + "="*45)
    for size in poolsizes:
        data = stats[size]
        if data["count"] > 0:
            avg_att = data["attempts"] / data["count"]
            avg_time = data["time"] / data["count"]
            print(f"Pool: {size:<5} | Avg Attempts: {avg_att:<8.1f} | Avg Time: {avg_time:.4f}s")
        else:
            print(f"Pool: {size:<5} | No successful trials")

# Execute
pool_sizes = [50, 500, 1000]
doc2_paths = [f"doc2_{i}.txt" for i in range(1, 5)]
run_attack("doc1.txt", doc2_paths, pool_sizes)