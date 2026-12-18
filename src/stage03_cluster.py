"""Stage 03 — reproduce the clustering and analyses of cluster_analysis.ipynb.

Input: assets/dataset.csv, generated exclusively by stage01.
Feature metadata: assets/data/deparas__ProbFeatures.csv.
Outputs: CSV tables and PNG figures under assets/tables_thesis and
assets/figures_thesis, plus the labeled dataset.

The six-cluster MinMaxScaler/KMeans configuration is preserved. The elbow
method has an explicit seed; figure styling and numerical-only aggregation
are adapted for a non-interactive runtime.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import MinMaxScaler

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
DATA = ASSETS / "data"
TABLES = ASSETS / "tables_thesis"
FIGURES = ASSETS / "figures_thesis"
EXCLUDED = ("id", "ClusterName", "IdBranch", "State",
            "DummyInsideShopping", "DummyPrimeZone")
PAIRS = ((0, 1), (0, 2), (0, 3), (1, 4))


def creating_clusters(df: pd.DataFrame, dfx: pd.DataFrame, n: int = 6):
    """Exact KMeans configuration and MinMax preprocessing from the notebook."""
    x = dfx
    x_scaled = MinMaxScaler().fit_transform(x)
    kmeans = KMeans(init="random", n_clusters=n, n_init=10, max_iter=300,
                    random_state=42).fit(x_scaled)
    clusters = pd.DataFrame(kmeans.labels_, columns=["Cluster"]).astype(int)
    return df.join(clusters), x, np.array(x), clusters, kmeans


def creates_cluster_pivot_table(df: pd.DataFrame) -> pd.DataFrame:
    pt = pd.pivot_table(
        df, values="IdBranch", index="ClusterName", columns="Cluster",
        fill_value=0, aggfunc="count",
    ).reset_index()
    return pt.rename(columns={i: f"C{i+1}" for i in range(6)})


def creates_dispersion_table(df: pd.DataFrame, dp: pd.DataFrame) -> pd.DataFrame:
    """Original std/mean per variable and cluster, adapted for pandas >=2."""
    averages = df.groupby("Cluster").mean(numeric_only=True).T
    deviations = df.groupby("Cluster").std(numeric_only=True).T
    cluster_ids = sorted(df["Cluster"].unique())
    means = averages.rename(columns={i: f"C{i+1}Mean" for i in cluster_ids})
    stds = deviations.rename(columns={i: f"C{i+1}Std" for i in cluster_ids})
    table = means.join(stds)
    for i in cluster_ids:
        table[f"C{i+1}Disp"] = table[f"C{i+1}Std"] / table[f"C{i+1}Mean"]
    table.index.name = "Features"
    meta = dp[["FeatureGrouping", "Features"]].drop_duplicates()
    return pd.merge(meta, table.reset_index(), how="left", on="Features")


def save_figure(name: str, *, dpi: int = 100) -> None:
    plt.savefig(FIGURES / name, dpi=dpi, bbox_inches="tight")
    plt.close()


def export_elbow(x: pd.DataFrame, *, seed: int) -> None:
    # The original elbow method uses RAW (unscaled) x; KMeans uses scaled x.
    # Fix the previously unspecified elbow seed to make this output reproducible.
    values = []
    for k in range(1, 11):
        model = KMeans(n_clusters=k, random_state=seed, n_init=10).fit(x)
        values.append({"n_clusters": k, "inertia": model.inertia_})
    pd.DataFrame(values).to_csv(TABLES / "elbow_inertia.csv", index=False)
    plt.figure(figsize=(8, 5))
    plt.plot([r["n_clusters"] for r in values],
             [r["inertia"] for r in values], marker="o")
    plt.title("Elbow method")
    plt.xlabel("Number of clusters")
    plt.ylabel("Inertia")
    plt.tight_layout()
    save_figure("elbow_method.png")


def export_scatter_plots(x: np.ndarray, labels: pd.Series,
                         features: list[str]) -> None:
    for a, b in PAIRS:
        plt.figure(figsize=(8, 6))
        plt.scatter(x[:, a], x[:, b], c=labels, s=10, cmap="viridis", alpha=.65)
        plt.xlabel(features[a])
        plt.ylabel(features[b])
        plt.title(f"Original feature scatter: {a} × {b}")
        save_figure(f"scatter_{a}_{b}.png")

    # 17x3 layout from cell 30, with the final variable also plotted.
    fig, axes = plt.subplots(17, 3, figsize=(18, 57), sharex=True)
    for k, ax in enumerate(axes.flat):
        ax.scatter(x[:, 1], x[:, k], c=labels, s=2, cmap="viridis", alpha=.4)
        ax.set_title(features[k], fontsize=9)
    fig.suptitle("Cluster scatter plots by feature (reference: feature 2)")
    fig.tight_layout()
    save_figure("scatter_all_features.png", dpi=80)


def export_centroid_plots(centers: np.ndarray, features: list[str]) -> None:
    # Centroids live in the SCALED feature space, as in the notebook.
    pd.DataFrame(centers, columns=features).rename_axis("Cluster").to_csv(
        TABLES / "cluster_centroids_scaled.csv"
    )
    for a, b in PAIRS:
        plt.figure(figsize=(7, 5))
        plt.scatter(centers[:, a], centers[:, b],
                    c="black", s=200, alpha=.5)
        for i in range(len(centers)):
            plt.annotate(str(i), (centers[i, a], centers[i, b]), xytext=(5, 3),
                         textcoords="offset points")
        plt.xlabel(features[a] + " (scaled)")
        plt.ylabel(features[b] + " (scaled)")
        plt.title(f"Cluster centroids: {a} × {b}")
        save_figure(f"centroids_{a}_{b}.png")


def export_feature_distributions(df: pd.DataFrame,
                                 features: list[str]) -> None:
    # The original notebook defines this plot but does not execute it.
    fig, axes = plt.subplots(17, 3, figsize=(18, 57))
    # 53 columns would exceed its 51-cell layout; use original 51 model features.
    for name, ax in zip(features, axes.flat):
        sns.histplot(data=df, x=name, ax=ax, bins=30)
        ax.set_title(name, fontsize=9)
        ax.set_xlabel("")
    fig.tight_layout()
    save_figure("feature_distributions.png", dpi=80)


def export_pairplot(df: pd.DataFrame, x: pd.DataFrame) -> None:
    # In the notebook c2 is selected and the first 10 joined columns used:
    # id, ClusterName and the first eight model features. Only the eight
    # numeric features are plotted by seaborn.
    data = x.loc[df["ClusterName"].eq("c2"), x.columns[:8]]
    grid = sns.pairplot(data, diag_kind="hist",
                        plot_kws={"s": 8, "alpha": .5})
    grid.fig.suptitle("Pairplot: original group c2", y=1.005)
    grid.savefig(FIGURES / "pairplot_c2.png", dpi=90, bbox_inches="tight")
    plt.close(grid.fig)


def export_thesis_summaries(df: pd.DataFrame, x: pd.DataFrame,
                            dp: pd.DataFrame, metadata: pd.DataFrame) -> None:
    """Regenerate the earlier supplementary outputs using the same fitted labels."""
    features = x.columns.tolist()
    groups = dp[["Features", "FeatureGrouping"]].drop_duplicates().set_index("Features")["FeatureGrouping"]
    sizes = df["Cluster"].value_counts().sort_index().rename_axis("Cluster")
    sizes.rename("Branches").to_csv(TABLES / "cluster_sizes.csv")
    means = df.groupby("Cluster")[features].mean().T
    stds = df.groupby("Cluster")[features].std().T
    dispersion = stds.div(means.where(means.ne(0)))
    for filename, table in (("cluster_means", means), ("cluster_std", stds),
                            ("cluster_dispersion", dispersion)):
        output = table.copy()
        output.insert(0, "FeatureGrouping", groups.reindex(table.index))
        output.to_csv(TABLES / f"{filename}.csv", index_label="Features")

    # Retain the previous supplementary definition: unweighted z-scores
    # across cluster means, distinct from the frozen thesis workbook formulas.
    row_std = means.std(axis=1, ddof=0).replace(0, np.nan)
    zscores = means.sub(means.mean(axis=1), axis=0).div(row_std, axis=0).fillna(0)
    output = zscores.copy()
    output.insert(0, "FeatureGrouping", groups.reindex(zscores.index))
    output.to_csv(TABLES / "cluster_zscores.csv", index_label="Features")
    group_profiles = zscores.groupby(groups.reindex(zscores.index)).mean()
    group_profiles.index.name = "FeatureGrouping"
    group_profiles.to_csv(TABLES / "macro_group_profiles.csv")
    group_dispersion = dispersion.groupby(groups.reindex(dispersion.index)).mean()
    group_dispersion.index.name = "FeatureGrouping"
    group_dispersion.to_csv(TABLES / "macro_group_dispersion.csv")
    pd.crosstab(df["ClusterName"], df["Cluster"]).to_csv(TABLES / "cluster_contingency.csv")
    df.to_csv(TABLES / "clustered_dataset.csv", index=False)
    metadata.to_csv(TABLES / "model_parameters.csv", index=False)

    plt.figure(figsize=(7.5, 4.5))
    sns.barplot(x=sizes.index.astype(str), y=sizes.values)
    plt.xlabel("K-means cluster")
    plt.ylabel("Branches")
    plt.title("Number of branches by cluster")
    plt.tight_layout()
    save_figure("cluster_sizes.png", dpi=180)

    for table, filename, title in (
        (dispersion, "dispersion.png", "Within-cluster dispersion (std / mean)"),
        (zscores, "zscore_profiles.png", "Cluster feature profiles — z-score"),
        (group_profiles, "macro_group_profiles.png", "Macro-group mean z-score"),
        (group_dispersion, "macro_group_dispersion.png", "Mean macro-group dispersion"),
    ):
        plt.figure(figsize=(11, max(5, min(14, 0.26 * len(table)))))
        sns.heatmap(table, cmap="coolwarm", center=0, annot=len(table) <= 8, fmt=".2f")
        plt.tick_params(labelsize=7)
        plt.title(title)
        plt.tight_layout()
        save_figure(filename, dpi=180)

    coordinates = PCA(n_components=2).fit_transform(MinMaxScaler().fit_transform(x))
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x=coordinates[:, 0], y=coordinates[:, 1],
                    hue=df["Cluster"].astype(str), s=15, alpha=0.55, linewidth=0)
    plt.title("K-means clusters — PCA of MinMax-scaled features")
    plt.xlabel("PC1")
    plt.ylabel("PC2")
    plt.tight_layout()
    save_figure("clusters_pca.png", dpi=180)


def run(dataset: Path = ASSETS / "dataset.csv", *,
        data_dir: Path = DATA, elbow_seed: int = 42) -> pd.DataFrame:
    """Cluster the exact stage01 dataset; no generation occurs in stage03."""
    for path in (ASSETS, TABLES, FIGURES):
        if not path.is_dir():
            raise FileNotFoundError(f"Missing pre-existing asset directory: {path}")

    df = pd.read_csv(dataset, dtype={"id": str}, float_precision="round_trip")
    dp = pd.read_csv(data_dir / "deparas__ProbFeatures.csv", float_precision="round_trip")
    features = [name for name in df.columns if name not in EXCLUDED]
    x = df[features]
    df, x, X, clusters, kmeans = creating_clusters(df, x, 6)

    df.to_csv(ASSETS / "cluster_analysis_dataset.csv", index=False)
    clusters.to_csv(TABLES / "cluster_labels.csv", index=False)
    creates_cluster_pivot_table(df).to_csv(TABLES / "cluster_pivot.csv", index=False)
    tb = creates_dispersion_table(df, dp)
    tb.to_csv(TABLES / "table_dispersion_notebook.csv", index=False)
    tb.groupby("FeatureGrouping", as_index=False).mean(numeric_only=True).to_csv(
        TABLES / "macro_dispersion_notebook.csv", index=False
    )
    metadata = pd.DataFrame([{
        "source_dataset": dataset.name,
        "n_samples": len(df), "n_features": len(features),
        "n_clusters": 6, "init": "random", "n_init": 10, "max_iter": 300,
        "kmeans_random_state": 42, "elbow_seed": elbow_seed,
        "preprocessor": "MinMaxScaler", "inertia": kmeans.inertia_,
    }])
    metadata.to_csv(TABLES / "cluster_model_notebook.csv", index=False)
    export_elbow(x, seed=elbow_seed)
    export_scatter_plots(X, df["Cluster"], features)
    export_centroid_plots(kmeans.cluster_centers_, features)
    export_feature_distributions(df, features)
    export_pairplot(df, x)
    export_thesis_summaries(df, x, dp, metadata)
    print(f"stage03: {len(df)} rows, {len(features)} input features, "
          f"clusters={df['Cluster'].nunique()}; assets={ASSETS}")
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ASSETS / "dataset.csv")
    parser.add_argument("--data-dir", type=Path, default=DATA)
    parser.add_argument("--elbow-seed", type=int, default=42)
    args = parser.parse_args()
    run(args.input, data_dir=args.data_dir, elbow_seed=args.elbow_seed)


if __name__ == "__main__":
    main()
