"""Audit archived 2023 bank-branch data and reconstruct K-selection.

All observations come from data/historical; reported tables are not overwritten.
Usage: python src/stage04_audit.py
"""
from __future__ import annotations

import csv
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score, calinski_harabasz_score
from sklearn.preprocessing import MinMaxScaler

ROOT = Path(__file__).resolve().parents[1]
HIST = ROOT / "data" / "historical"
PARAMS = ROOT / "data" / "parameters"
TAB = ROOT / "outputs" / "audit" / "tables"
FIG = ROOT / "outputs" / "audit" / "figures"
N = np.array([400, 300, 2500, 700, 500, 800], dtype=int)
EXCLUDED = {"id", "ClusterName", "IdBranch", "State", "Cluster",
            "DummyInsideShopping", "DummyPrimeZone"}


def rows(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))


def valid_rows(path: Path, feature_index: int, known: set[str],
               numeric_start: int):
    result = {}
    for row in rows(path):
        if len(row) < numeric_start + 6:
            continue
        name = row[feature_index].strip()
        if name not in known:
            continue
        try:
            v = np.array([float(x) for x in row[numeric_start:numeric_start+6]])
        except ValueError:
            continue
        result[name] = v
    return result


def read_archives():
    a1 = pd.read_csv(HIST / "table_dispersion__a1.csv")
    a3 = pd.read_csv(HIST / "table_dispersion__a3.csv")
    names = list(a1["Features"])
    assert len(names) == len(set(names)) == 51, "Expected exactly 51 unique model features"
    a3 = a3[a3["Features"].isin(names)]  # historical sheet includes summary rows
    assert len(a3) == len(names) and set(a3["Features"]) == set(names), "Mean and dispersion workbook feature inventories differ"
    a3 = a3.set_index("Features").loc[names].reset_index()
    means = a1.iloc[:, 2:8].to_numpy(float)
    dispersion = a3.iloc[:, 2:8].to_numpy(float)
    known = set(names)
    archive_c1 = valid_rows(HIST / "tables__c1.csv", 2, known, 3)
    archive_a3 = valid_rows(HIST / "tables__a3.csv", 1, known, 2)
    assert len(archive_c1) == len(archive_a3) == 51, "Published tables incomplete"
    err_means = max(np.max(np.abs(means[i] - archive_c1[name])) for i, name in enumerate(names))
    err_disp = max(np.max(np.abs(dispersion[i] - archive_a3[name])) for i, name in enumerate(names))
    assert err_means < 1e-7, f"Published cluster means mismatch: {err_means}"
    assert err_disp < 1e-9, f"Published dispersion mismatch: {err_disp}"

    # Historical workbook b5 contains multiple panels; inspect all possible
    # feature-name columns and choose the six-score panel with least deviation.
    score_rows = rows(HIST / "tables__b5.csv")
    matched = 0
    score_errors = []
    for name, means_row in zip(names, means):
        center = means_row - means_row.mean()
        denominator = np.mean(np.abs(center))
        expected = center / denominator if denominator else np.zeros(6)
        best = float("inf")
        for row in score_rows:
            for j, cell in enumerate(row):
                if cell.strip() != name or len(row) < j + 7:
                    continue
                try:
                    candidate = np.array([float(s) for s in row[j+1:j+7]])
                except ValueError:
                    continue
                best = min(best, float(np.max(np.abs(candidate - expected))))
        if np.isfinite(best):
            matched += 1
            score_errors.append(best)
    assert matched >= 45, f"Only {matched}/51 standardized score rows located"
    assert np.median(score_errors) < 0.04, "Standardized workbook disagrees with mean-absolute-deviation scores"
    print(f"ARCHIVES: PASS means={len(archive_c1)} rows error={err_means:.3g}; "
          f"dispersion={len(archive_a3)} rows error={err_disp:.3g}; "
          f"standardized score rows={matched}, median error={np.median(score_errors):.4f}")
    return names, means, dispersion


def geography():
    table = rows(HIST / "tables__b10.csv")
    codes, counts = [], []
    for row in table:
        if len(row) < 7:
            continue
        code = row[0].strip()
        if len(code) != 2 or not code.isupper():
            continue
        try:
            p = np.array([float(s) for s in row[1:7]])
        except ValueError:
            continue
        codes.append(code)
        counts.append(np.rint(p * N).astype(int))
    count = np.vstack(counts)
    assert len(codes) == 27, f"Expected 27 federative units, got {len(codes)}"
    assert np.array_equal(count.sum(axis=0), N), f"State counts do not sum to cluster sizes: {count.sum(axis=0)}"
    pd.DataFrame(count, index=codes, columns=[f"C{i}" for i in range(1, 7)]).rename_axis("state").to_csv(TAB / "state_by_cluster_counts.csv")
    tested = count[count.sum(axis=1) > 0]
    stat, pval, df, _ = chi2_contingency(tested, correction=False)
    v = np.sqrt(stat / (tested.sum() * min(tested.shape[0]-1, tested.shape[1]-1)))
    print(f"F. Geography: chi-square={stat:.6f}, df={df}, p={pval:.6f}, Cramer's V={v:.6f}")
    pd.DataFrame([dict(chi_square=stat, df=df, p_value=pval, cramers_v=v,
                       n_states=len(codes), branches=int(count.sum()))]).to_csv(TAB / "geography_test.csv", index=False)
    return dict(chi_square=stat, df=df, p_value=pval, cramers_v=v)


def model_k(y, k):
    return KMeans(n_clusters=k, init="random", n_init=10,
                  max_iter=300, random_state=42).fit_predict(y)


def run_k():
    df = pd.read_csv(HIST / "cluster_analysis__Sheet1.csv", dtype={"id": str})
    assert len(df) == 5200, "Archived dataset should contain 5200 branches"
    features = [c for c in df if c not in EXCLUDED]
    assert len(features) == 51, f"Expected 51 features, found {len(features)}"
    x = df[features].to_numpy(float)
    x_scaled = MinMaxScaler().fit_transform(x)
    true = df["ClusterName"].astype("category").cat.codes.to_numpy()
    result = []
    print("G. Archived-data K-selection")
    print("K,adjusted_Rand,silhouette,Calinski_Harabasz,simple_dispersion,weighted_dispersion,max_dispersion")
    for k in range(2, 11):
        fit = model_k(x_scaled, k)
        sizes = np.bincount(fit)
        cv = []
        for j in range(k):
            xx = x[fit == j]
            mu = xx.mean(axis=0)
            std = xx.std(axis=0, ddof=1)
            ratio = np.divide(std, mu, out=np.full(len(mu), np.nan), where=mu != 0)
            cv.append(100 * np.nanmean(ratio))
        cv = np.array(cv)
        scores = dict(K=k,
           adjusted_Rand_index=adjusted_rand_score(true, fit),
           silhouette=silhouette_score(x_scaled, fit, sample_size=3000, random_state=0),
           calinski_harabasz=calinski_harabasz_score(x_scaled, fit),
           simple_dispersion=cv.mean(),
           weighted_dispersion=cv @ sizes / sizes.sum(),
           maximum_dispersion=cv.max())
        print(",".join(str(scores[q]) for q in scores))
        result.append(scores)
    t = pd.DataFrame(result)
    t.to_csv(TAB / "k_selection.csv", index=False, float_format="%.10g")
    raw = model_k(x, 6)
    raw_ari = adjusted_rand_score(true, raw)
    scaled_ari = t.loc[t.K == 6, "adjusted_Rand_index"].item()
    negative = 100 * np.mean((x < 0).any(axis=1))
    print(f"G. K=6 unscaled ARI={raw_ari:.6f}; minmax ARI={scaled_ari:.6f}; branches with any negative field={negative:.3f}%")
    assert scaled_ari > 0.99, "Archived design labels should be recoverable at K=6"
    pd.DataFrame([dict(unscaled_K6_ARI=raw_ari, minmax_K6_ARI=scaled_ari,
                       negative_branch_percent=negative)]).to_csv(TAB / "archive_diagnostics.csv", index=False)

    fig, ax = plt.subplots(2, 1, figsize=(7.5, 7), sharex=True)
    ax[0].plot(t.K, t.adjusted_Rand_index, "-o", label="Adjusted Rand index")
    ax[0].plot(t.K, t.silhouette, "-s", label="Silhouette")
    ax[0].set_ylabel("Scores")
    ax[0].legend(loc="upper left", fontsize=9)
    ax[1].plot(t.K, t.simple_dispersion, "-o", label="Simple mean")
    ax[1].plot(t.K, t.weighted_dispersion, "-s", label="Branch-weighted mean")
    ax[1].plot(t.K, t.maximum_dispersion, "-^", label="Maximum group mean")
    ax[1].axhline(20, linestyle=":", color="black", label="20% threshold")
    ax[1].set_ylabel("Relative dispersion (%)")
    ax[1].set_xlabel("Number of groups K")
    ax[1].legend(loc="upper right", fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG / "k_selection.png", dpi=180)
    plt.close(fig)
    return t


def parameter_summary():
    dp = pd.read_csv(PARAMS / "deparas__ProbFeatures.csv")
    names = ("AvgMonthlyRevenueThousands", "AvgMonthlyOperationalCostThousands",
             "AvgMonthlyOperationalLossThousands", "AvgMontlhyEBITDA")
    out = dp[dp.Features.isin(names)][["ClusterName", "Features", "Mean", "Std"]]
    out.to_csv(TAB / "generator_accounting_parameters.csv", index=False)
    print("GENERATOR: saved accounting parameters for all six design groups")


def main():
    for path in (TAB, FIG):
        path.mkdir(parents=True, exist_ok=True)
    read_archives()
    geography()
    run_k()
    parameter_summary()


if __name__ == "__main__":
    main()
