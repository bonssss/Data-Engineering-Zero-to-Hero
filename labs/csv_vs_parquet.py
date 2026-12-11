# csv_vs_parquet.py: CSV vs Parquet: file size and read time for the same 1 million rows.
import time, os
import numpy as np, pandas as pd

n = 1_000_000
rng = np.random.default_rng(42)
df = pd.DataFrame({
    "order_id": np.arange(n),
    "city": rng.choice(["Kolkata", "Mumbai", "Delhi", "Bengaluru", "Pune"], n),
    "amount": rng.integers(199, 5000, n),
    "status": rng.choice(["DELIVERED", "PLACED", "CANCELLED"], n),
})
os.makedirs("out", exist_ok=True)
df.to_csv("out/big.csv", index=False)
df.to_parquet("out/big.parquet", index=False)

def best_of_3(read):
    times = []
    for _ in range(3):
        t = time.perf_counter(); read(); times.append(time.perf_counter() - t)
    return min(times)

csv_s = best_of_3(lambda: pd.read_csv("out/big.csv", usecols=["city", "amount"], engine="c"))
pq_s = best_of_3(lambda: pd.read_parquet("out/big.parquet", columns=["city", "amount"]))
print(f"CSV:     {os.path.getsize('out/big.csv') / 1e6:.1f} MB, read 2 columns in {csv_s:.3f}s")
print(f"Parquet: {os.path.getsize('out/big.parquet') / 1e6:.1f} MB, read 2 columns in {pq_s:.3f}s")
