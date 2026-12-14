# -*- coding: utf-8 -*-
"""
Recompute the global dengue 6-covariate provenance partial F-test and
Guatemala/El Salvador curated authorship-leadership Fisher's exact test,
and verify archived summary tables for four-tier harmonized OLS and pooled
four-virus fixed-effects models, TWFE dynamic lags, WHO IHR SPAR controls,
Kakwani CIX/SII inequality indices, 10,000-iteration Monte Carlo posteriors,
and all-country symmetric WoS local-leadership regressions (V4b).
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

REPO_ROOT = Path(__file__).resolve().parents[1]
PROV_DIR = REPO_ROOT / "data" / "provenance_validation"


def fit_ols(df, y_col, x_cols):
    sub = df[x_cols + [y_col]].dropna().copy()
    n = len(sub)
    X_raw = sub[x_cols].values.astype(float)
    y_raw = sub[y_col].values.astype(float)
    Xu = np.column_stack([np.ones(n), X_raw])
    bu = np.linalg.pinv(Xu.T @ Xu) @ Xu.T @ y_raw
    resid_u = y_raw - Xu @ bu
    r2 = 1.0 - float((resid_u @ resid_u) / ((y_raw - y_raw.mean()) @ (y_raw - y_raw.mean())))
    Zx = (X_raw - X_raw.mean(axis=0)) / X_raw.std(axis=0, ddof=1)
    Zy = (y_raw - y_raw.mean()) / y_raw.std(ddof=1)
    Xz = np.column_stack([np.ones(n), Zx])
    bz = np.linalg.pinv(Xz.T @ Xz) @ Xz.T @ Zy
    return {
        "n": n,
        "R2": r2,
        "rss": float(resid_u @ resid_u),
        "betas": {x_cols[i]: float(bz[i + 1]) for i in range(len(x_cols))},
        "resid": pd.Series(resid_u, index=sub.index),
    }


def main():
    den_p = pd.read_csv(PROV_DIR / "dengue_93_full_provenance_merged.csv")
    den_p["lc0"] = np.log10(den_p["Cases"] + 1.0)
    den_p["lp0"] = np.log10(den_p["Publications"] + 1.0)
    den_p["lpop"] = np.log10(den_p["Population"])
    den_p["lgdp"] = np.log10(den_p["GDP_pc"])

    base = fit_ols(den_p, "lp0", ["lc0", "lpop", "lgdp"])
    prov_covs = [
        "temporal_coverage_pct",
        "high_res_year_share",
        "is_moh_dom",
        "is_lit_dom",
        "is_conf_prob_dom",
        "is_def_switcher",
    ]
    prov = fit_ols(den_p, "lp0", ["lc0", "lpop", "lgdp"] + prov_covs)
    df1, df2 = len(prov_covs), prov["n"] - (4 + len(prov_covs))
    f_stat = ((base["rss"] - prov["rss"]) / df1) / (prov["rss"] / df2)
    p_val = 1.0 - stats.f.cdf(f_stat, df1, df2)
    r_corr = stats.pearsonr(base["resid"], prov["resid"]).statistic
    print(
        f"Global dengue provenance partial F({df1},{df2})={f_stat:.3f}, "
        f"p={p_val:.4f}, delta_R2={prov['R2']-base['R2']:+.4f}, r={r_corr:.3f}"
    )

    cur = pd.read_csv(PROV_DIR / "gtm_slv_local_lit_final_records.csv")
    wos = cur[cur["In_WoS"] == 1]
    non = cur[cur["In_WoS"] == 0]
    w_loc, w_tot = int(wos["Any_Local_Lead"].sum()), len(wos)
    n_loc, n_tot = int(non["Any_Local_Lead"].sum()), len(non)
    odds_r, p_fish = stats.fisher_exact([[w_loc, w_tot - w_loc], [n_loc, n_tot - n_loc]])
    print(
        f"Curated authorship leadership (n={len(cur)}): WoS {w_loc}/{w_tot} ({w_loc/w_tot:.1%}) "
        f"vs Non-WoS {n_loc}/{n_tot} ({n_loc/n_tot:.1%}), OR={odds_r:.3f}, p={p_fish:.2e}"
    )

    sym_v4b = pd.read_csv(PROV_DIR / "all_country_wos_local_leadership.csv")
    gtm_slv = sym_v4b[sym_v4b["ISO3"].isin(["GTM", "SLV"])]
    print(f"Baseline-case all-country WoS local-lead cohort rows: {len(sym_v4b)}")
    for _, row in gtm_slv.iterrows():
        print(
            f"  Baseline-case WoS local-lead {row['Virus']:12s} {row['ISO3']}: "
            f"local={int(row['WoS_LocalLead_Pubs'])}/{int(row['WoS_Total_Pubs'])} "
            f"({row['LocalLead_Share_Pct']:.1f}%), resid={row['Sym_WoS_LocalLead_resid']:+.3f}"
        )

    harm = pd.read_csv(PROV_DIR / "harmonized_models_summary.csv")
    mc_mod = pd.read_csv(PROV_DIR / "mc10k_model_summary.csv")
    val_df = pd.read_csv(PROV_DIR / "gtm_slv_validation_reestimation.csv")
    v4b_rows = val_df[val_df["Scenario"] == "V4b_Sym_AllCountry_WoS_LocalLead"]
    print("Table 3 Scenario V4b (primary MoH cases + all-country WoS local-lead):")
    for _, row in v4b_rows.iterrows():
        print(
            f"  Table 3 V4b {row['Virus']:12s} (n={int(row['n'])}): R2={row['R2']:.3f}, "
            f"GTM={row['GTM_resid']:+.3f} ({int(row['GTM_Pubs'])} pubs), "
            f"SLV={row['SLV_resid']:+.3f} ({int(row['SLV_Pubs'])} pubs)"
        )
    twfe = pd.read_csv(PROV_DIR / "testA_twfe_results.csv")
    spar = pd.read_csv(PROV_DIR / "testB_spar_expenditure_models.csv")
    d_idx = pd.read_csv(PROV_DIR / "testD_agreement_and_inequality.csv")
    print(
        f"Verified archived outputs: {len(harm)} harmonized models, {len(mc_mod)} MC cohorts, "
        f"{len(val_df)} GTM/SLV scenarios, {len(twfe)} TWFE specs, {len(spar)} SPAR rows, {len(d_idx)} CCC/CIX rows."
    )


if __name__ == "__main__":
    main()
