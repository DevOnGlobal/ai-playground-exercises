"""Generates data/outages.csv: synthetic outage data with planted problems. Seed fixed, so output is stable."""
import numpy as np, pandas as pd, sys
rng = np.random.default_rng(42)
N = 500
regions = ["North", "South", "East", "West"]
region_w = [0.28, 0.22, 0.30, 0.20]
causes = ["Weather", "Equipment failure", "Planned maintenance", "Third-party damage", "Unknown"]
cause_w = [0.34, 0.26, 0.16, 0.14, 0.10]
start = pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365 * 24 * 60, N), unit="m")
region = rng.choice(regions, N, p=region_w)
cause = rng.choice(causes, N, p=cause_w)
base = {"North": 150, "South": 110, "East": 130, "West": 100}
mult = {"Weather": 1.5, "Equipment failure": 1.0, "Planned maintenance": 0.7, "Third-party damage": 1.1, "Unknown": 1.0}
minutes = np.array([base[r] * mult[c] for r, c in zip(region, cause)]) * rng.lognormal(0, 0.45, N)
end = start + pd.to_timedelta(minutes.round(), unit="m")
cust = (rng.lognormal(5.5, 0.8, N)).round().astype(int) + 10
df = pd.DataFrame({
    "outage_id": [f"OUT-{i:04d}" for i in range(1, N + 1)],
    "start_time": start, "end_time": end, "region": region, "cause": cause,
    "customers_affected": cust.astype(float), "crew_id": [f"C{x:02d}" for x in rng.integers(1, 13, N)],
})
df = df.sort_values("start_time").reset_index(drop=True)
# planted problems
bad = rng.choice(N, 10, replace=False)                       # end before start
df.loc[bad, ["start_time", "end_time"]] = df.loc[bad, ["end_time", "start_time"]].values
miss = rng.choice(np.setdiff1d(np.arange(N), bad), 14, replace=False)  # missing customers
df.loc[miss, "customers_affected"] = np.nan
out_i = rng.choice(np.setdiff1d(np.arange(N), np.concatenate([bad, miss])), 1)[0]
df.loc[out_i, "customers_affected"] = 1250000.0              # typo-sized outlier
for c in ["start_time", "end_time"]:
    df[c] = df[c].dt.strftime("%Y-%m-%d %H:%M")
df["customers_affected"] = df["customers_affected"].map(lambda v: "" if pd.isna(v) else str(int(v)))
noisy = rng.choice(N, 60, replace=False)                      # inconsistent region spelling
for k, i in enumerate(noisy):
    r = df.loc[i, "region"]
    df.loc[i, "region"] = [r.lower(), r.upper(), r + " "][k % 3]
dups = df.sample(12, random_state=7)                          # exact duplicates
df = pd.concat([df, dups]).sample(frac=1, random_state=3).reset_index(drop=True)
df.to_csv(sys.argv[1] if len(sys.argv) > 1 else "data/outages.csv", index=False)
print(len(df), "rows written")
