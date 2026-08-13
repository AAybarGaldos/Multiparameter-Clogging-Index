import pandas as pd
import matplotlib.pyplot as plt
import scikit_posthocs as sp
from scipy.stats import kruskal

alpha = 0.05

# -------------------------------
# PREPARE DATA
# -------------------------------
df = pd.DataFrame(
    selected_rows,
    columns=["FS < 2.0", "IDO_oIP", "kf_oIP", "Fr_I", "S_I", "CI"]
)

for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna()
parameters = ["FS < 2.0", "IDO_oIP", "kf_oIP", "Fr_I", "S_I"]

# -------------------------------
# DUNN POST-HOC TEST
# Pairwise comparison among CI classes
# -------------------------------
dunn_results = {}

for param in parameters:
    groups = [group[param].values for _, group in df.groupby("CI")]
    H, p_kw = kruskal(*groups)

    if p_kw > alpha:
        continue

    print(f"\nDunn test for {param} (Kruskal-Wallis p = {p_kw:.4f})")

    dunn = sp.posthoc_dunn(
        df, val_col=param, group_col="CI", p_adjust="bonferroni"
    )

    dunn_results[param] = dunn
    print(dunn)

    # Pairwise p-value matrix
    fig, ax = plt.subplots()
    im = ax.imshow(dunn.values)

    ax.set_xticks(range(len(dunn.columns)))
    ax.set_yticks(range(len(dunn.index)))
    ax.set_xticklabels(dunn.columns)
    ax.set_yticklabels(dunn.index)

    for i in range(len(dunn.index)):
        for j in range(len(dunn.columns)):
            ax.text(j, i, f"{dunn.iloc[i, j]:.3f}", ha="center", va="center")

    ax.set_title(f"Dunn post-hoc test: {param}")
    plt.tight_layout()
    plt.show()
