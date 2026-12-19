"""Numerical audit of the published tables in "Pragmatic Applications of Clustering
Algorithms in Financial Institutions and Retail Banking", version 5.

Input: Tables 5.1, 5.6, 5.9 and 5.11, transcribed below. No external file is needed.
Requires numpy and scikit-learn. Section E reconstructs the data set from the published
means and dispersions, assuming independent normal draws; its results are conditional on
that assumption and on rounding in the source tables.
"""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score, calinski_harabasz_score

SIZES = np.array([400, 300, 2500, 700, 500, 800])          # clusters C1 to C6
# variable ; family ; Table 5.6 means ; Table 5.1 dispersion (percent) ; Table 5.9 scores
DATA = """
NumberTellerCapacity;Size;8 8 5 5 2 8;25 26 39 39 60 27;1.02 0.93 -0.58 -0.52 -1.9 1.05
NumberManagerPersonalCapacity;Size;3 3 2 2 1 3;0 0 0 0 0 0;1 1 -0.5 -0.5 -2 1
NumberManagerBusinessCapacity;Size;3 3 2 2 1 3;0 0 0 0 0 0;1 1 -0.5 -0.5 -2 1
NumberATM;Size;10 10 6 7 3 10;19 20 33 27 64 20;1.02 1 -0.68 -0.31 -2.01 0.98
NumberPersonalClientsTierA;Size;1586 1209 1006 977 443 995;20 26 32 33 71 32;2.28 0.72 -0.12 -0.24 -2.46 -0.17
NumberPersonalClientsTierB;Size;3195 3185 2005 2013 900 2388;12 13 20 20 43 16;1.42 1.41 -0.43 -0.42 -2.15 0.17
NumberPersonalClientsTierC;Size;3983 4036 2495 3016 1967 3986;12 11 19 15 23 13;0.98 1.05 -1 -0.31 -1.7 0.98
NumberPersonalClientsTierD;Size;5554 5538 3493 4223 2833 5556;10 10 16 13 20 10;1 0.99 -1.02 -0.31 -1.67 1.01
NumberINSSClients;Size;1616 1594 995 1201 800 1599;10 10 16 13 19 10;1.04 0.97 -1.01 -0.33 -1.66 0.99
NumberSalaryAccounts;Size;2026 2002 1251 1259 557 2007;12 11 20 19 41 12;1.03 0.98 -0.54 -0.52 -1.94 0.99
NBusinessClientsTierA;Size;120 75 75 75 34 75;6 10 11 11 23 11;3 -0.04 -0.06 -0.07 -2.81 -0.02
NBusinessClientsTierB;Size;351 351 220 221 176 351;9 9 14 15 17 9;1 1 -0.8 -0.8 -1.41 1
NBusinessClientsTierC;Size;717 719 452 540 361 721;9 9 14 12 17 9;0.99 1 -0.99 -0.34 -1.67 1.01
NBusinessClientsTierD;Size;1365 1377 848 1025 677 1362;11 11 19 16 24 12;0.99 1.04 -1.01 -0.32 -1.67 0.98
AvgMonthlyIncomePersonalClientTierA;Business Potential;7166 7158 4494 5401 3579 3610;7 7 11 9 14 14;1.44 1.44 -0.55 0.12 -1.24 -1.21
AvgMonthlyIncomePersonalClientTierB;Business Potential;4816 4801 3007 3633 2390 2403;10 9 16 13 19 20;1.44 1.42 -0.55 0.14 -1.23 -1.22
AvgMonthlyIncomePersonalClientTierC;Business Potential;3597 3554 2250 2688 1808 1780;13 14 20 18 27 27;1.48 1.41 -0.54 0.11 -1.21 -1.25
AvgMonthlyIncomePersonalClientTierD;Business Potential;2751 2822 1737 2089 1430 1408;21 20 33 28 40 39;1.38 1.52 -0.59 0.1 -1.18 -1.23
AvgMonthlyINSSBenefitsAmount;Business Potential;3125 3134 1953 2353 1541 1581;18 18 29 24 36 35;1.43 1.45 -0.56 0.12 -1.26 -1.19
AvgMonthlySalaryValue;Business Potential;4518 4476 2799 3373 2239 2250;11 11 17 14 21 21;1.47 1.42 -0.56 0.12 -1.23 -1.21
AvgMonthlyEBITDABusinessClientTierA;Business Potential;798971 795564 499852 601541 395625 400210;10 10 16 14 19 20;1.45 1.42 -0.55 0.13 -1.24 -1.21
AvgMonthlyEBITDABusinessClientTierB;Business Potential;511614 521253 319601 383358 247501 257656;20 20 33 26 42 41;1.4 1.5 -0.55 0.1 -1.28 -1.18
AvgMonthlyEBITDABusinessClientTierC;Business Potential;234016 235871 150661 180402 118902 118179;31 29 47 41 62 61;1.39 1.44 -0.51 0.17 -1.24 -1.25
AvgMonthlyEBITDABusinessClientTierD;Business Potential;140693 140278 87845 105593 70371 70210;6 6 9 7 12 12;1.45 1.43 -0.56 0.12 -1.22 -1.23
BranchSizeSquareMeters;Size;805 601 502 599 396 800;10 13 16 13 21 10;1.52 -0.13 -0.93 -0.14 -1.79 1.48
AvgMonthlyATMPaymentsTransactions;Transaction Volume;39790 40054 25045 29838 20211 11320;10 9 16 13 20 36;1.36 1.39 -0.3 0.24 -0.85 -1.85
AvgMonthlyATMWithdrawTransactions;Transaction Volume;32125 32004 20073 24120 16178 9202;9 10 16 13 19 35;1.38 1.36 -0.31 0.26 -0.86 -1.83
AvgMonthlyATMTransferTransactions;Transaction Volume;23988 23959 15001 18054 12030 6742;9 10 16 12 20 37;1.37 1.36 -0.3 0.27 -0.86 -1.84
AvgMonthlyATMDepositTransactions;Transaction Volume;30270 30528 18949 22674 15039 8744;10 10 16 14 20 35;1.36 1.4 -0.31 0.24 -0.88 -1.81
AvgMonthlyATMTransactions;Transaction Volume;127229 126952 79428 95167 62548 63846;10 10 16 13 21 20;1.45 1.44 -0.55 0.11 -1.25 -1.2
AvgMonthlyTellerPaymentsTransactions;Transaction Volume;31954 31913 19979 24026 15684 15913;10 10 16 13 21 20;1.44 1.43 -0.54 0.13 -1.25 -1.21
AvgMonthlyTellerWithdrawTransactions;Transaction Volume;28780 28879 18097 21618 14400 14483;10 11 16 13 20 20;1.44 1.46 -0.55 0.11 -1.23 -1.22
AvgMonthlyTellerTransferTransactions;Transaction Volume;24007 23710 14974 18048 11927 12099;10 10 16 13 21 19;1.47 1.4 -0.56 0.13 -1.24 -1.2
AvgMonthlyTellerDepositTransactions;Transaction Volume;39683 39545 24840 30008 19976 20011;10 10 16 13 21 20;1.44 1.42 -0.56 0.13 -1.22 -1.22
AvgMonthlyTellerTransactions;Transaction Volume;126287 123783 77713 94124 62721 62457;10 10 16 13 20 19;1.49 1.38 -0.57 0.12 -1.21 -1.22
AvgMonthlyManagerPersonalLoanTransactions;Credit;323 319 200 241 162 240;10 10 16 13 20 13;1.54 1.46 -0.96 -0.13 -1.75 -0.15
AvgMonthlyManagerBusinessLoanTransactions;Credit;480 482 301 359 240 363;9 9 17 13 19 14;1.48 1.52 -0.95 -0.16 -1.78 -0.11
AvgMonthlyManagerPersonalInvestmentTransactions;Investment;159 79 100 120 79 120;11 20 16 13 21 14;2.11 -1.29 -0.42 0.46 -1.29 0.43
AvgMonthlyManagerBusinessInvestmentTransactions;Investment;238 120 150 178 120 181;9 19 16 13 21 13;2.14 -1.3 -0.42 0.4 -1.29 0.47
AvgMonthlyManagerTransactions;Transaction Volume;1203 1187 754 899 596 904;10 11 16 13 20 13;1.54 1.46 -0.94 -0.14 -1.81 -0.11
AvgMonthlyRevenueThousands;Financial Health;879283 876584 662031 657211 442454 662513;10 10 13 13 20 14;1.51 1.49 -0.29 -0.33 -2.1 -0.28
AvgMonthlyOperationalCostThousands;Financial Health;239104 241601 67424 179663 120175 240248;9 11 35 14 19 10;0.98 1.02 -1.93 -0.03 -1.04 1
AvgMonthlyOperationalLossThousands;Financial Health;80660 81093 22529 60066 39405 80205;10 10 36 13 20 10;1 1.02 -1.91 -0.03 -1.06 0.98
AvgMontlhyEBITDA;Financial Health;556841 280023 420083 418740 282672 558893;10 20 14 14 20 10;1.49 -1.51 0.01 -0.01 -1.48 1.51
AvgMonthlySavingsAccountDeposit;Transaction Value;875 881 549 662 434 662;10 10 16 14 20 12;1.48 1.52 -0.96 -0.11 -1.81 -0.11
AvgMonthlyPersonalLoanAmount;Transaction Value;1785 1824 1124 1354 892 1336;10 10 16 14 20 14;1.43 1.57 -0.94 -0.11 -1.77 -0.18
AvgMonthlyBusinessLoanAmount;Transaction Value;39720 39972 24962 30300 20133 30075;9 11 16 12 19 13;1.48 1.52 -0.98 -0.09 -1.79 -0.13
AvgMonthlyPersonalCreditCardPaymentAmount;Credit;1281 1270 798 962 646 796;10 9 16 13 21 16;1.52 1.47 -0.76 0.02 -1.47 -0.77
AvgMonthlyBusinessCreditCardPaymentAmount;Credit;7988 7996 5043 6014 4003 5050;11 10 16 14 20 16;1.5 1.5 -0.74 0 -1.53 -0.73
AvgMonthlyPersonalInvestmentsAmount;Transaction Value;1928 958 1190 1429 958 972;10 20 16 14 21 19;2.35 -0.96 -0.17 0.65 -0.96 -0.91
AvgMonthlyBusinessInvestmentsAmount;Transaction Value;15971 8074 10067 12029 7991 10022;10 20 16 13 19 15;2.39 -1.19 -0.28 0.61 -1.23 -0.3
"""
# state, then percentage of the branches of C1 to C6 (Table 5.11)
STATES = """
SP 22 25 22 22 24 21
MG 13 10 10 9 11 10
RJ 8 10 8 9 7 7
BA 8 7 7 9 9 7
PR 6 4 6 7 5 6
RS 5 4 6 4 5 6
PE 6 6 5 4 4 5
PA 4 4 5 5 5 4
CE 4 4 4 4 4 3
SC 3 4 4 4 4 4
GO 4 3 3 4 3 4
MA 4 2 3 4 3 4
PB 2 1 2 2 2 2
AM 1 1 2 2 1 2
MT 2 1 2 2 2 2
ES 1 1 2 1 2 2
PI 1 2 1 1 1 3
DF 2 1 2 2 2 1
AL 2 2 2 1 1 2
RN 1 2 1 2 2 0
MS 1 1 1 1 1 2
SE 2 2 1 1 1 1
TO 1 1 1 1 1 1
RO 1 1 1 0 0 1
AP 0 0 0 1 0 1
AC 0 0 0 0 0 0
RR 0 0 0 0 0 0
"""
rows = [r.split(";") for r in DATA.strip().splitlines()]
NAMES = [r[0] for r in rows]
FAMILY = np.array([r[1] for r in rows])
MEAN, DISP, SCORE = (np.array([list(map(float, r[i].split())) for r in rows]) for i in (2, 3, 4))
FAMILIES = list(dict.fromkeys(sorted(FAMILY)))
W = SIZES / SIZES.sum()
row = lambda name: MEAN[NAMES.index(name)]


def abs_dev(a, axis=-1):
    """Mean absolute deviation about the mean."""
    return np.abs(a - a.mean(axis=axis, keepdims=True)).mean(axis=axis)


def title(s):
    print("\n" + s + "\n" + "-" * len(s))


title("A. Which deviation do the standardized tables use?")
centered = MEAN - MEAN.mean(1, keepdims=True)
for label, scale in (("population standard deviation", MEAN.std(1)),
                     ("sample standard deviation", MEAN.std(1, ddof=1)),
                     ("mean absolute deviation", abs_dev(MEAN))):
    err = np.abs(centered / scale[:, None] - SCORE).max(1)
    print(f"Table 5.9 with {label:30s}: rows matched within 0.03 = {(err <= .03).sum():2d} of 51")
print("Largest |score| in Table 5.9:", np.abs(SCORE).max(),
      "| bound for six values: sample", round(5 / 6**.5, 3), " population", round(5**.5, 3))
print("Rows beyond the sample bound:", (np.abs(SCORE).max(1) > 5 / 6**.5).sum())
print("Table 5.10 'SD' recomputed as standard deviation   :", SCORE.std(0).round(2))
print("Table 5.10 'SD' recomputed as mean absolute deviation:", abs_dev(SCORE, 0).round(2))
print("Table 5.8 'dispersion' recomputed as mean absolute deviation / mean of raw cluster means:")
for f in FAMILIES:
    m = MEAN[FAMILY == f]
    print(f"   {f:20s} {np.mean(abs_dev(m) / m.mean(1)):.3f}   weighted score {np.mean(SCORE[FAMILY == f] @ W):+.2f}")

title("B. Averages of Table 5.1")
print("By cluster, 51 variables:", DISP.mean(0).round(1))
print("By cluster, seven families:", np.mean([DISP[FAMILY == f].mean(0) for f in FAMILIES], 0).round(1))
print("Simple mean", round(DISP.mean(), 1), "| branch-weighted mean", round((DISP @ W).mean(), 1))
SD = DISP / 100 * MEAN
nz = DISP.mean(1) > 0
pred = 100 * SD.mean(1, keepdims=True) / MEAN
res = (DISP - pred)[nz]
print("Model dispersion = sigma_j / mean_cj: R squared",
      round(1 - (res**2).sum() / ((DISP[nz] - DISP[nz].mean())**2).sum(), 3),
      "| mean absolute error (percentage points)", round(np.abs(res).mean(), 2))
print("Floor area, absolute dispersion by cluster:", SD[NAMES.index("BranchSizeSquareMeters")].round(1))
print("Five lowest simple means:", [(NAMES[i], round(DISP[i].mean(), 1)) for i in np.argsort(DISP.mean(1))[:5]])

title("C. Accounting and additivity checks on Table 5.6")
R, C, L, E = (row(k) for k in ("AvgMonthlyRevenueThousands", "AvgMonthlyOperationalCostThousands",
                               "AvgMonthlyOperationalLossThousands", "AvgMontlhyEBITDA"))
print("Revenue - cost - loss:", R - C - L)
print("Reported EBITDA      :", E)
print("Cost ratio C3/C4", round(C[2] / C[3], 3), "| loss ratio C3/C4", round(L[2] / L[3], 3))
print("Annual network revenue if the unit is thousands: %.1f trillion" % (12 * (R @ SIZES) / 1e9))
for who, parts in (("ATM", ("Payments", "Withdraw", "Transfer", "Deposit")),
                   ("Teller", ("Payments", "Withdraw", "Transfer", "Deposit")),
                   ("Manager", ("PersonalLoan", "BusinessLoan", "PersonalInvestment", "BusinessInvestment"))):
    s = sum(row(f"AvgMonthly{who}{p}Transactions") for p in parts)
    print(f"{who:8s} components / total:", (s / row(f"AvgMonthly{who}Transactions")).round(3))

title("D. Orientation of Financial Health and overall order")
fh = SCORE[FAMILY == "Financial Health"]
print("As published (cost and loss count as favorable):", fh.mean(0).round(2))
print("Cost and loss with reversed sign               :", (fh * np.array([[1], [-1], [-1], [1]])).mean(0).round(2))
print("Mean score, 51 variables :", SCORE.mean(0).round(2))
print("Mean score, seven families:", np.mean([SCORE[FAMILY == f].mean(0) for f in FAMILIES], 0).round(2))

title("E. Reconstruction of the experiment")
g = np.repeat(np.arange(6), SIZES)


def simulate(seed, factor=1.0):
    rng = np.random.default_rng(seed)
    return MEAN.T[g] + factor * SD.T[g] * rng.standard_normal((SIZES.sum(), len(NAMES)))


def zscore(x):
    s = x.std(0)
    return (x - x.mean(0)) / np.where(s > 0, s, 1)


fit = lambda x, k, seed=0: KMeans(k, n_init=20, random_state=seed).fit_predict(x)
for factor, note in ((1.0, "Table 5.1 read as standard deviation / mean"),
                     (np.sqrt(np.pi / 2), "Table 5.1 read as mean absolute deviation / mean")):
    print(note)
    for seed in range(3):
        x = simulate(seed, factor)
        for label, y in (("raw", x), ("standardized", zscore(x))):
            lab = fit(y, 6, seed)
            print(f"   seed {seed} {label:13s} adjusted Rand index {adjusted_rand_score(g, lab):.3f}  sizes {sorted(np.bincount(lab).tolist())}")
    print("   branches with at least one negative value: %.1f%%" % (100 * (simulate(0, factor) < 0).any(1).mean()))
x = simulate(0)
y = zscore(x)
share = x.var(0) / x.var(0).sum()
top = np.argsort(-share)[:6]
print("Share of raw total variance held by six variables: %.1f%%" % (100 * share[top].sum()), [NAMES[i] for i in top])
pooled = np.sqrt((SD**2 * W).sum(1))
d = [(np.sqrt((((MEAN[nz, a] - MEAN[nz, b]) / pooled[nz])**2).sum()), a + 1, b + 1) for a in range(6) for b in range(a)]
print("Closest pair of group means, in within-group standard deviations: %.1f (C%d, C%d)" % min(d))
print("K   Rand   silhouette  Calinski-Harabasz  dispersion: simple  weighted  maximum")
for k in range(1, 11):
    lab = fit(y, k)
    cvk = np.array([100 * np.mean(x[lab == c].std(0, ddof=1) / x[lab == c].mean(0)) for c in range(k)])
    nk = np.bincount(lab)
    q = (silhouette_score(y, lab), calinski_harabasz_score(y, lab)) if k > 1 else (np.nan, np.nan)
    print(f"{k:2d}  {adjusted_rand_score(g, lab):.3f}  {q[0]:10.3f}  {q[1]:17.0f}  {cvk.mean():18.1f}  {cvk @ nk / nk.sum():8.1f}  {cvk.max():7.1f}")

title("F. State of location versus cluster (Table 5.11)")
st = [r.split() for r in STATES.strip().splitlines()]
P = np.array([list(map(float, r[1:])) for r in st])
print("Column totals:", P.sum(0))


def chi(p):
    o = p / 100 * SIZES
    o = o[o.sum(1) > 0]
    e = o.sum(1, keepdims=True) * o.sum(0) / o.sum()
    return ((o - e)**2 / e).sum(), o.sum()


base = (P / 100 * SIZES).sum(1) + 2
base /= base.sum()
rng = np.random.default_rng(1)
null = [np.round(100 * np.array([rng.multinomial(m, base) / m for m in SIZES])).T for _ in range(5000)]
stat, total = chi(P)
print("Cramer's V: %.3f | simulated p-value under independence with the same rounding: %.2f"
      % (np.sqrt(stat / total / 5), np.mean([chi(h)[0] >= stat for h in null])))
sp = P[0] / 100 * SIZES
print("Estimated share of each cluster among Sao Paulo branches:", (sp / sp.sum()).round(3), "| network:", W.round(3))
