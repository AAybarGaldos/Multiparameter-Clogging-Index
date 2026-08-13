import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# INPUTS
# -------------------------------
excel_path = ".xlsx"
sheet_name = "CI_Class"
output_dir = "results"

os.makedirs(output_dir, exist_ok=True)

ki_col = "CI_class"
score_col = "CI_score"

# -------------------------------
# READ AND PREPARE DATA
# -------------------------------
df = pd.read_excel(excel_path, sheet_name=sheet_name)
df.columns = df.columns.str.strip()

def standardize_ci_class(value):
    """Convert CI class labels to integers from 1 to 5."""
    if pd.isna(value):
        return np.nan
    return int(str(value).strip().upper().replace("K", ""))

df["CI_num"] = df[ki_col].apply(standardize_ci_class)
df = df[df["CI_num"].isin([1, 2, 3, 4, 5])].dropna(subset=[score_col])

# Group CI scores by clogging class
groups = [df.loc[df["CI_num"] == ci, score_col].values for ci in range(1, 6)]
labels = ["CI₁", "CI₂", "CI₃", "CI₄", "CI₅"]

# -------------------------------
# PLOT
# -------------------------------
fig, ax = plt.subplots(figsize=(8, 5))

ax.boxplot(groups, positions=np.arange(1, 6), widths=0.55,
           patch_artist=True, showfliers=False)

# Individual observations with reproducible jitter
rng = np.random.default_rng(42)

for position, values in enumerate(groups, start=1):
    if len(values) == 0:
        continue
    x = rng.normal(position, 0.06, size=len(values))
    ax.scatter(x, values, alpha=0.8)

# Labels and formatting
ax.set_xticks(np.arange(1, 6))
ax.set_xticklabels(labels)
ax.set_xlabel("Clogging Index")
ax.set_ylabel("CI score")
ax.grid(alpha=0.3)

plt.tight_layout()
plt.show()
