import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import kruskal

# -------------------------------
# # KRUSKAL-WALLIS TEST
# Evaluate parameter discrimination across CI classes

#PREPARE DATA
# -------------------------------
df = pd.DataFrame(
    selected_rows,
    columns=["IDO_oIP", "kf_oIP", "FS < 2.0", "Fr_I", "S_I", "CI"]
).copy()

for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["CI"])
df["CI"] = df["CI"].round().astype(int)
df = df[df["CI"].isin([1, 2, 3, 4, 5])]

parameters = ["IDO_oIP", "kf_oIP", "FS < 2.0", "Fr_I", "S_I"]

# -------------------------------
# KRUSKAL-WALLIS EFFECT SIZE
# Epsilon-squared quantifies the magnitude of class differentiation
# -------------------------------
results = []

for param in parameters:
    data = df[["CI", param]].dropna()
    groups = [group[param].values for _, group in data.groupby("CI")]

    k = len(groups)
    n = len(data)

    if k < 2 or n <= k:
        H, p, eps2 = np.nan, np.nan, np.nan
    else:
        H, p = kruskal(*groups)
        eps2 = max(0.0, float((H - k + 1) / (n - k)))

    results.append([param, n, k, H, p, eps2])

res = pd.DataFrame(
    results,
    columns=["Parameter", "n", "k", "H_statistic", "p_value", "epsilon_squared"]
).sort_values("epsilon_squared")

print(res)

# -------------------------------
# FOREST PLOT
# -------------------------------
fig, ax = plt.subplots()

y = np.arange(len(res))
x = res["epsilon_squared"].values

ax.hlines(y, xmin=0, xmax=x)
ax.plot(x, y, "o")

ax.set_yticks(y)
ax.set_yticklabels(res["Parameter"])
ax.set_xlabel(r"Effect size ($\varepsilon^2_H$)")
ax.set_title("Effect size across CI classes")

for i, (eps2, p) in enumerate(zip(res["epsilon_squared"], res["p_value"])):
    if np.isfinite(eps2):
        ax.text(eps2 + 0.01, i, f"p={p:.3f}", va="center")

ax.grid(axis="x", alpha=0.3)

plt.tight_layout()
plt.show()
