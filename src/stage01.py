"""Stage 01 — generate the synthetic branch dataset from CSV parameters.

The default thesis profile reproduces the generation in cluster_analysis.ipynb.
The optional legacy profile retains the fixed parameters from create_dataframes.ipynb.
Both profiles use a single shared generator; the original notebook feature
order and random-number call order are preserved.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import random

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
DATA = ASSETS / "data"
COUNTS = (("c1", 2500), ("c2", 800), ("c3", 700),
          ("c4", 400), ("c5", 300), ("c6", 500))


# Historical parameter definitions from create_dataframes.ipynb.
# Retained only for the explicit legacy profile.
def CreatesDFStateProba():
    #
    State = ['AC','AL','AP','AM','BA','CE','DF','ES','GO','MA','MT','MS','MG','PA','PB',
             'PR','PE','PI','RJ','RN','RS','RO','RR','SC','SP','SE','TO']
    #
    Population = [906876,3365351,877613,4269995,14985284,9240580,3094325,4108508,7206589,7153262,
                  3567234,2839188,21411923,8777124,4059905,11597484,9674793,3289290,17463349,3560903,
                  11466630,1815278,652713,7338473,46649132,2338474,1607363]
    #
    df = pd.DataFrame({'State':State,'Population':Population})
    #
    df['Apriori'] = df['Population']/df['Population'].sum()
    #
    return df

#
def CreatesDFDP(k):
    #
    Features = ['NumberTellerCapacity','NumberManagerPersonalCapacity','NumberManagerBusinessCapacity','NumberATM',
    'NumberPersonalClientsTierA','NumberPersonalClientsTierB','NumberPersonalClientsTierC','NumberPersonalClientsTierD',
    'NumberINSSClients','NumberSalaryAccounts','NBusinessClientsTierA','NBusinessClientsTierB','NBusinessClientsTierC',
    'NBusinessClientsTierD','AvgMonthlyIncomePersonalClientTierA','AvgMonthlyIncomePersonalClientTierB',
    'AvgMonthlyIncomePersonalClientTierC','AvgMonthlyIncomePersonalClientTierD','AvgMonthlyINSSBenefitsAmount',
    'AvgMonthlySalaryValue','AvgMonthlyEBITDABusinessClientTierA','AvgMonthlyEBITDABusinessClientTierB',
    'AvgMonthlyEBITDABusinessClientTierC','AvgMonthlyEBITDABusinessClientTierD','BranchSizeSquareMeters',
    'AvgMonthlyATMPaymentsTransactions','AvgMonthlyATMWithdrawTransactions','AvgMonthlyATMTransferTransactions',
    'AvgMonthlyATMDepositTransactions','AvgMonthlyATMTransactions','AvgMonthlyTellerPaymentsTransactions',
    'AvgMonthlyTellerWithdrawTransactions','AvgMonthlyTellerTransferTransactions','AvgMonthlyTellerDepositTransactions',
    'AvgMonthlyTellerTransactions','AvgMonthlyManagerPersonalLoanTransactions',
    'AvgMonthlyManagerBusinessLoanTransactions',
    'AvgMonthlyManagerPersonalInvestmentTransactions','AvgMonthlyManagerBusinessInvestmentTransactions',
    'AvgMonthlyManagerTransactions','AvgMonthlyRevenueThousands','AvgMonthlyOperationalCostThousands',
    'AvgMonthlyOperationalLossThousands','AvgMontlhyEBITDA','AvgMonthlySavingsAccountDeposit',
    'AvgMonthlyPersonalLoanAmount','AvgMonthlyBusinessLoanAmount','AvgMonthlyPersonalCreditCardPaymentAmount',
    'AvgMonthlyBusinessCreditCardPaymentAmount','AvgMonthlyPersonalInvestmentsAmount',
    'AvgMonthlyBusinessInvestmentsAmount',
    ]
    #
    FeatureGrouping = ['Size', 'Size', 'Size', 'Size', 'Size', 'Size', 'Size', 'Size', 'Size', 'Size', 'Size', 'Size',
     'Size', 'Size', 'BusinessPotential', 'BusinessPotential', 'BusinessPotential', 'BusinessPotential',
     'BusinessPotential', 'BusinessPotential', 'BusinessPotential', 'BusinessPotential', 'BusinessPotential',
     'BusinessPotential', 'BusinessPotential', 'TransactionVolume', 'TransactionVolume', 'TransactionVolume',
     'TransactionVolume', 'TransactionVolume', 'TransactionVolume', 'TransactionVolume', 'TransactionVolume',
     'TransactionVolume', 'TransactionVolume', 'Credit', 'Credit', 'Investment', 'Investment', 'TransactionVolume',
     'FinancialHealth', 'FinancialHealth', 'FinancialHealth', 'FinancialHealth', 'TransactionValue',
     'TransactionValue', 'TransactionValue', 'Credit', 'Credit', 'TransactionValue', 'TransactionValue']
    #
    MeanC1 = [19000, 25000, 79000, 15000, 20000, 5000, 10000, 25000, 500000, 320000, 150000, 88000,
             1950, 4500, 3000, 2250, 1750, 150, 300, 100, 200, 750, 120000, 40000, 800, 1200, 1125, 550000,
             2800, 550, 25000, 20000, 78000, 15000, 18000, 350000, 500, 75, 220, 450, 850, 6, 1000, 2, 2,
             1000, 2000, 2500, 3500, 1250, 5]
    #
    MeanC2 = [8550, 11250, 63200, 6750, 9000, 5000, 10000, 30000, 400000, 256000, 120000, 70400, 1560,
             3600, 2400, 1800, 1400, 180, 360, 120, 240, 900, 240000, 80000, 800, 960, 1350, 660000, 2240,
             660, 20000, 16000, 62400, 12000, 14400, 560000, 800, 34, 264, 720, 1360, 10, 1600, 3, 3,
             450, 2000, 4000, 5600, 2000, 8]
    #
    MeanC3 = [22800, 30000, 94800, 18000, 24000, 6000, 12000, 30000, 600000, 384000, 180000, 105600, 2340,
             5400, 3600, 2700, 2100, 180, 360, 120, 240, 900, 180000, 60000, 960, 1440, 1350, 660000, 3360,
             660, 30000, 24000, 93600, 18000, 21600, 420000, 600, 90, 264, 540, 1020, 7, 1200, 2, 2,
             1200, 2400, 3000, 4200, 1500, 6]
    #
    MeanC4 = [30400, 40000, 126400, 24000, 32000, 8000, 16000, 40000, 800000, 512000, 240000, 140800, 3120,
             7200, 4800, 3600, 2800, 240, 480, 160, 320, 1200, 240000, 80000, 1280, 1920, 1800, 880000, 4480, 880,
             40000, 32000, 124800, 24000, 28800, 560000, 800, 120, 352, 720, 1360, 10, 1600, 3, 3, 1600, 3200, 4000,
             5600, 2000, 8]
    #
    MeanC5 = [30400, 40000, 126400, 24000, 32000, 8000, 8000, 40000, 800000, 512000, 240000, 140800, 3120,
             7200, 4800, 3600, 2800, 120, 480, 80, 320, 1200, 240000, 80000, 1280, 960, 1800, 880000, 4480, 880,
             40000, 32000, 124800, 24000, 28800, 280000, 600, 75, 352, 720, 1360, 10, 1600, 3, 3, 1200,
             3200, 4000, 5600, 2000, 8]
    #
    MeanC6 = [22800, 30000, 94800, 18000, 24000, 6000, 12000, 30000, 600000, 384000, 180000, 105600, 2340,
             5400, 3600, 2700, 2100, 180, 360, 120, 240, 900, 180000, 60000, 960, 1440, 1350, 660000, 3360, 660,
             30000, 24000, 93600, 18000, 21600, 420000, 600, 90, 264, 540, 1020, 7, 1200, 
             2, 2, 1200, 2400, 3000, 4200, 1500, 6]
    #
    df = pd.DataFrame({'Features':Features,
                       'FeatureGrouping':FeatureGrouping,
                       'c1':MeanC1,
                       'c2':MeanC2,
                       'c3':MeanC3,
                       'c4':MeanC4,
                       'c5':MeanC5,
                       'c6':MeanC6,
                      })
    #
    df = pd.melt(df, id_vars = ['FeatureGrouping','Features'], value_vars=['c1','c2','c3','c4','c5','c6'])
    #
    df.rename(columns = {'value':'Mean','variable':'ClusterName'}, inplace = True)
    #
    df['Std'] = k * df['Mean']
    #
    return df


def read_parameters(data_dir: Path = DATA, *, profile: str = "thesis"):
    """Load parameters without relying on Excel or modifying historical values."""
    dummy = pd.read_csv(data_dir / "deparas__dummy.csv", float_precision="round_trip")
    if profile == "legacy":
        return CreatesDFDP(k=0.15), CreatesDFStateProba(), dummy
    if profile != "thesis":
        raise ValueError(f"Unknown generation profile: {profile}")
    return (
        pd.read_csv(data_dir / "deparas__ProbFeatures.csv", float_precision="round_trip"),
        pd.read_csv(data_dir / "deparas__state.csv", float_precision="round_trip"),
        dummy,
    )


def create_cluster(dp: pd.DataFrame, cluster: str, dpuf: pd.DataFrame,
                   dpdummy: pd.DataFrame, n: int) -> pd.DataFrame:
    """Port of CreateCluster; preserve reverse feature order and RNG call order."""
    parameters = dp[dp["ClusterName"] == cluster]
    names = list(parameters.Features)
    means = list(parameters.Mean)
    deviations = list(parameters.Std)
    m = len(names)
    if m != 51:
        raise ValueError(f"{cluster}: expected 51 features; got {m}")
    df = pd.DataFrame({"id": np.arange(1, n + 1)})
    df["id"] = df["id"].astype(int).apply(lambda x: "{0:0>4}".format(x)).astype(str)
    df["ClusterName"] = parameters["ClusterName"].unique()[0]
    df["IdBranch"] = df["ClusterName"] + "_" + df["id"]
    for k in range(m):
        i = m - k - 1
        values = np.round(np.random.normal(means[i], deviations[i], n), 0).astype(int)
        df = df.join(pd.DataFrame({names[i]: values}))
    for feature in ("NumberManagerBusinessCapacity",
                    "NumberManagerPersonalCapacity", "NumberTellerCapacity"):
        df.loc[df[feature] <= 0, feature] = 1
    df["State"] = random.choices(
        population=list(dpuf.State.unique()),
        weights=list(dpuf.Apriori.unique()),
        k=n,
    )
    for feature in ("DummyInsideShopping", "DummyPrimeZone"):
        p = dpdummy[
            (dpdummy["ClusterName"] == cluster) & (dpdummy["Features"] == feature)
        ]["Probability"].values[0]
        df[feature] = random.choices(population=[1, 0], weights=[p, 1-p], k=n)
    return df


def generate_dataset(dp: pd.DataFrame, dpuf: pd.DataFrame,
                     dpdummy: pd.DataFrame) -> pd.DataFrame:
    frames = [create_cluster(dp, name, dpuf, dpdummy, n) for name, n in COUNTS]
    return pd.concat(frames).reset_index().drop(columns="index")


def run(*, data_dir: Path = DATA,
        output: Path = ASSETS / "dataset.csv",
        seed: int | None = 42, profile: str = "thesis") -> pd.DataFrame:
    """Generate and persist the only input dataset used by stages 02 and 03."""
    if not output.parent.is_dir():
        raise FileNotFoundError(f"Output directory must exist: {output.parent}")
    if seed is not None:
        np.random.seed(seed)
        random.seed(seed)
    df = generate_dataset(*read_parameters(data_dir, profile=profile))
    df.to_csv(output, index=False)
    print(f"stage01: {len(df)} rows, {len(df.columns)} columns, "
          f"profile={profile}, seed={seed} -> {output}")
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=ASSETS / "dataset.csv")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--profile", choices=("thesis", "legacy"), default="thesis")
    args = parser.parse_args()
    run(data_dir=args.data_dir, output=args.output, seed=args.seed, profile=args.profile)


if __name__ == "__main__":
    main()
