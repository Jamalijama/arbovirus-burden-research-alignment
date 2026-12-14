# Arbovirus Burden and Research Capacity

Processed datasets, statistical scripts, and supplementary tables accompanying the manuscript:

> *Unequal alignment between arbovirus disease burden and research capacity: cross-country evidence across four viruses and mechanistic insights from chikungunya, 1985–2026*

**Version:** `1.5.0` | **Zenodo DOI:** [10.5281/zenodo.24632309](https://doi.org/10.5281/zenodo.24632309)

## Repository Structure

```text
.
├── CITATION.cff
├── LICENSE
├── README.md
├── requirements.txt
├── data/
│   ├── cohorts/                # Burden, population, GDP, GBD residual summaries, and README_IHME_GBD.txt
│   ├── panels/                 # Country-year whole/fractional panels, HHI, funding, and MNCS tables
│   ├── topics/                 # BERTopic UT-to-topic assignments, stability metrics, and income-bias tests
│   ├── openalex/               # Stratified OpenAlex audit sample (n = 2,000; raw CC0 ISO-2 codes) and WoS DOI list
│   ├── sensitivity/            # 3-database comparisons (WoS/OpenAlex/PubMed), HC3/SLM/SEM, cutoffs, 2-yr lags, and 2x-10x stress tests
│   ├── provenance_validation/  # OpenDengue (n = 93) & PAHO ARCA audits, 4-tier harmonized tables, TWFE/SPAR/CIX summaries, 10k MC posteriors, V4b, & GTM/SLV validation
│   └── raw_wos/                # Target directory for licensed Web of Science TSV exports
├── scripts/
│   ├── utils/
│   │   ├── country_norm.py
│   │   └── wos_matching.py
│   ├── 01_audit_corpus_and_gbd.py
│   ├── 02_compute_regressions_and_inequity.py
│   └── 03_provenance_harmonization_mc_validation.py
└── supplementary/
    ├── Supplementary_Table_S1.xlsx  # Four independent Web of Science corpora and retrieval counts
    ├── Supplementary_Table_S2.xlsx  # Multivariable OLS estimates, fractional counts, and VIF diagnostics (Dengue n = 93)
    ├── Supplementary_Table_S3.xlsx  # WHO Member State burden totals, publication counts, and OLS residuals (n = 183 rows)
    ├── Supplementary_Table_S4.xlsx  # WHO SPAR, Kakwani CIX/SII, OpenDengue provenance, TWFE lags, 10k MC, and GTM/SLV V1-V5 (incl. V4b)
    ├── Supplementary_Table_S5.xlsx  # GBD 2021 parity, 2x-10x stress tests, OpenAlex/PubMed 3-database comparisons, HC3/spatial models, cutoffs, and 2-yr lags
    ├── Supplementary_Table_S6.xlsx  # BERTopic taxonomy of 19 chikungunya topics
    └── Supplementary_Table_S7.xlsx  # Income-group topic prevalence comparison and statistical tests
```

## Data Availability and Licensing Scope

Raw bibliographic exports from the Web of Science (WoS) Core Collection (7 June 2026) are excluded under Clarivate licensing terms. Source IHME GBD 2021 extracts and country-level modeled incidence totals (`GBD_Inc_2008_2021`) are also excluded under the IHME Free-of-Charge Non-Commercial User Agreement; GHDx query parameters are documented in `data/cohorts/README_IHME_GBD.txt`.

Processed files included in `data/` cover:

* Country-level burden–output cohorts, whole- and fractional-count country–year panels, funding summaries, and year-normalized citation tables.
* BERTopic accession-number (`UT`) topic assignments without abstracts or full text.
* Stratified OpenAlex/PubMed audit records. Note that `data/openalex/openalex_chik_sample_2000.csv` retains raw OpenAlex CC0 ISO-2 affiliation codes prior to WHO Member State aggregation.
* OpenDengue v1.3 (`dengue_93_full_provenance_merged.csv`) and PAHO ARCA provenance audits, four-tier harmonized summaries, 10,000-draw Monte Carlo posteriors, and symmetric WoS local-leadership counts (`V4b`).
* Archived regression tables from the secondary test modules: `testA_twfe_results.csv` (country–year TWFE dynamic lags), `testB_spar_expenditure_models.csv` (WHO IHR SPAR and health-expenditure controls), and `testD_agreement_and_inequality.csv` (Lin's CCC and Kakwani CIX/SII indices).
* Curated Guatemala and El Salvador surveillance summaries and the de-identified 151-paper four-database authorship-leadership inventory (`gtm_slv_local_lit_final_records.csv`; raw affiliation text and author emails removed).

### WoS Corpora (Core Collection; Article & Review)

* **Chikungunya**: `TS=("Chikungunya" OR "CHIKV")` (11,569 initial records; 9,430 unique UTs, 1985–2026)
* **Dengue**: Parallel Topic-field search (30,623 unique UTs, 1902–2027; burden models restricted to 2008–2024)
* **Zika**: Parallel Topic-field search (11,395 unique UTs, 1987–2027; burden models restricted to 2015–2024)
* **West Nile virus**: Parallel Topic-field search (11,238 unique UTs, 1942–2026; burden models restricted to 2008–2024)

Public epidemiological, health-system, and socioeconomic inputs come from OpenDengue v1.3, PAHO ARCA, US CDC ArboNET, ECDC Surveillance Atlas, IHME GBD 2021 (GHDx), World Bank WDI, WHO GHO (IHR SPAR and GHED), OpenAlex, PubMed (NCBI), MSPAS/LNS Guatemala, MINSAL/INS El Salvador, and Crossref regional journal metadata.

## Version 1.5.0 Notes (WHO Member State Unification)

In v1.5.0, Hong Kong SAR, China, Macao SAR, China, and Taiwan, China are unified under China (`CHN`) at the raw WoS `UT` level. This update covers OpenDengue v1.3 (`n = 93`), IHME GBD 2021 (`n = 87`), OpenAlex (`n = 75` with ≥ 5 articles), pooled four-virus fixed-effects models (`N = 183, G = 114`), and all chikungunya panels (`9,430` unique UTs). The unmerged 96-jurisdiction benchmark is retained for reference in `Supplementary_Table_S4.xlsx` (`S4c`).

Version 1.5.0 also removes `GBD_Inc_2008_2021` from `dengue_gbd2021_sensitivity.csv`, drops redundant `*_prov` columns from `dengue_93_full_provenance_merged.csv`, strips raw affiliation strings/emails from `gtm_slv_local_lit_final_records.csv`, removes duplicate `testC_*` files, unifies `worldbank_pop_gdp.csv` to the 215 country/territory rows with updated `CHN` values, and fixes the `Taiwan (Province of China)` mapping and upfront input guards in `scripts/02_compute_regressions_and_inequity.py`.

## Usage

Tested with Python 3.13:

```bash
pip install -r requirements.txt
python scripts/01_audit_corpus_and_gbd.py
python scripts/03_provenance_harmonization_mc_validation.py
```

* `01_audit_corpus_and_gbd.py` checks cohort residual correlations and gap sets (and audits raw WoS exports when placed in `data/raw_wos/`).
* `03_provenance_harmonization_mc_validation.py` recomputes the global dengue 6-covariate provenance partial *F*-test and the 151-paper authorship Fisher's exact test, then verifies the archived summary tables (`harmonized_models_summary.csv`, `mc10k_model_summary.csv`, `gtm_slv_validation_reestimation.csv`, `testA_twfe_results.csv`, `testB_spar_expenditure_models.csv`, and `testD_agreement_and_inequality.csv`).

To regenerate downstream WoS-derived tables from licensed exports, place the four tab-delimited WoS TSV files in `data/raw_wos/` (or set `WOS_RAW_DIR`) and download GBD 2021 dengue incidence into `data/cohorts/ihme_gbd2021_dengue_incidence.csv` per `data/cohorts/README_IHME_GBD.txt`, then run:

```bash
python scripts/02_compute_regressions_and_inequity.py
```

The script checks for all required external files upfront and exits without modifying existing CSVs if any are missing.

## License

* Python scripts in `scripts/`: [MIT License](LICENSE).
* Derived summary tables in `data/` and `supplementary/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), except GBD 2021-derived figures and residuals, which are restricted to **non-commercial reuse** under the [IHME Free-of-Charge Non-Commercial User Agreement](https://www.healthdata.org/data-tools-practices/data-practices/ihme-free-charge-non-commercial-user-agreement).
