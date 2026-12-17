# Tanzania Universal Health Insurance (UHI) — Actuarial Sustainability Model

An interactive 5-year (2026–2030) actuarial solvency, capitation, premium-indexing, and cross-subsidy simulator built from scratch in Python and Streamlit.

**Live App:** *(paste your `.streamlit.app` URL here after deploying)*

## Background & Problem Statement
On January 26, 2026, Tanzania launched its nationwide Universal Health Insurance scheme (*Bima ya Afya kwa Wote*), anchored by the **Fahari Afya** household package priced at **TZS 150,000 per year** for a household of up to 6 members covering 372 essential services.

This project models a core actuarial sustainability question: **can a flat TZS 150,000 annual household contribution remain solvent over five years against rising medical inflation and utilization—and what combination of provider payment reforms, inflation indexing, subsidies, or formal-sector cross-subsidies closes the gap?**

> **Note on scope:** This is a **v1 illustrative policy prototype** built to demonstrate actuarial cash-flow mechanics, not a statutory or regulatory valuation for NHIF or TIRA. Core parameter values outside the published statutory rates are illustrative assumptions designed for scenario stress-testing.

## Key Features
- **Fee-for-Service vs. Capitation Toggle:** Compare open-ended utilization claims (`Lives × Utilization × Cost/Visit`) against fixed per-capita provider payments.
- **Inflation Indexing & Medical Trend Gap:** Measure the annual gap between medical cost inflation and premium growth (`Medical Inflation − Premium Growth`).
- **Government Subsidy & Formal-Sector Cross-Subsidy:** Stress-test targeted per-household subsidies and transfers from the standard 6% formal payroll contribution.
- **5-Year Solvency Verdict & Export:** Dynamic KPI cards, Revenue vs. Claims line chart, Cumulative Reserve trajectory bar chart, and one-click CSV export.

## Baseline Illustrative Assumptions (2026)
| Parameter | Value | Basis |
| :--- | :--- | :--- |
| Initial Households | 100,000 | Illustrative cohort |
| Average Household Size | 5 members | Illustrative average (up to 6 covered under *Fahari Afya*) |
| Annual Household Premium | TZS 150,000 | Published *Fahari Afya* rate (2026) |
| Annual Enrollment Growth | 15% | Illustrative assumption |
| Utilization Rate (FFS) | 1.8 visits / person / yr | Illustrative assumption |
| Average Claim Cost (FFS) | TZS 25,000 / visit | Illustrative assumption |
| Capitation Rate (Reform) | TZS 24,000 / person / yr | Illustrative assumption |
| Annual Medical Inflation | 8% | Illustrative assumption |
| Administrative Expense Rate | 10% of revenue | Illustrative assumption |

## Key Scenario Findings (2026–2030, No Subsidy)
| Scenario | 2026 Loss Ratio | 2030 Loss Ratio | 2030 Cumulative Reserve | Solvency Outcome |
| :--- | :---: | :---: | :---: | :--- |
| **1. Baseline (Fee-for-Service)** | 150.0% | 204.1% | TZS -90.78B | Immediate, compounding deficit |
| **2. Capitation Only (Frozen Premium)** | 80.0% | 108.8% | TZS -5.94B | Surplus in 2026–2027, deficit by 2029 |
| **3. Capitation + 5% Premium Indexing** | 80.0% | 89.5% | TZS +4.99B | Solvent across the 5-year horizon |

**Core Takeaway:** Moving from fee-for-service to capitation drastically improves early solvency, but freezing premiums while medical costs compound still pushes the fund into deficit within four years. Narrowing the medical trend gap through modest indexing, subsidies, or formal-sector cross-subsidies is essential for long-term stability.

## Tech Stack & Project Structure
- **`model.py`** — Core actuarial projection engine (`run_projection`) using `pandas`.
- **`app.py`** — Interactive Streamlit web dashboard.
- **`requirements.txt`** — Python dependencies (`streamlit`, `pandas`).

## Run Locally
```bash
git clone [https://github.com/rajabshekabughi-cell/Tanzania-uhi-actuarial-model.git](https://github.com/rajabshekabughi-cell/Tanzania-uhi-actuarial-model.git)
cd Tanzania-uhi-actuarial-model
pip install -r requirements.txt
streamlit run app.py
```

## Planned v2 Enhancements
- Inpatient vs. outpatient claims split and high-cost tail modeling
- Adverse selection loading for voluntary informal-sector cohorts
- IBNR (Incurred But Not Reported) claims-lag reserve calculation
- Sensitivity heatmap across utilization rates and medical inflation
- Calibration with published NHIF/TIRA aggregate claims statistics

## Author
Built as Project #1 of a 10-project Tanzania-focused actuarial portfolio covering Government & Public Policy, Healthcare Analytics, Parametric & Microinsurance, Climate-Adjusted Credit Risk, Cyber Insurance, and InsurTech.
