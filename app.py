import streamlit as st
from model import run_projection

# --- PAGE SETUP ---
st.set_page_config(page_title="Bima ya Afya Actuarial Simulator", layout="wide")
st.title("Tanzania Universal Health Insurance — Actuarial Sustainability Model")
st.markdown("Interactive 5-year (2026–2030) solvency, capitation, indexing & cross-subsidy stress-test.")

# --- SIDEBAR CONTROLS ---
st.sidebar.header("1. Core Assumptions")
households = st.sidebar.number_input("Initial Households (2026)", 10_000, 2_000_000, 100_000, step=10_000)
annual_premium = st.sidebar.number_input("Annual Premium / Household (TZS)", 50_000, 500_000, 150_000, step=10_000)
gov_subsidy = st.sidebar.number_input("Gov Subsidy / Household (TZS)", 0, 300_000, 0, step=10_000)

st.sidebar.subheader("2. Premium Indexing")
index_premium = st.sidebar.checkbox("Index Premium to Inflation", value=False)
if index_premium:
    premium_escalation = st.sidebar.slider("Annual Premium Growth (%)", 0.0, 15.0, 5.0, step=0.5) / 100
else:
    premium_escalation = 0.0

st.sidebar.subheader("3. Claims & Payment Model")
use_capitation = st.sidebar.checkbox("Enable Capitation Reform", value=False)
if use_capitation:
    capitation_rate = st.sidebar.slider("Capitation per Person / Year (TZS)", 10_000, 60_000, 24_000, step=1_000)
    utilization = 1.8
    claim_cost = 25_000
else:
    utilization = st.sidebar.slider("Utilization Rate (Visits / Person / Yr)", 0.5, 4.0, 1.8, step=0.1)
    claim_cost = st.sidebar.slider("Average Cost per Visit (TZS)", 10_000, 100_000, 25_000, step=2_500)
    capitation_rate = 24_000

medical_inflation = st.sidebar.slider("Annual Medical Inflation (%)", 0.0, 20.0, 8.0, step=0.5) / 100
enrollment_growth = st.sidebar.slider("Annual Enrollment Growth (%)", 0.0, 40.0, 15.0, step=1.0) / 100

st.sidebar.subheader("4. Formal-Sector Cross-Subsidy")
formal_workers = st.sidebar.number_input("Formal Salaried Contributors", 0, 1_000_000, 0, step=10_000)
avg_monthly_salary = st.sidebar.number_input("Avg Monthly Salary (TZS)", 200_000, 5_000_000, 600_000, step=50_000)
cross_subsidy_share = st.sidebar.slider("Share of 6% Payroll Transferred (%)", 0.0, 50.0, 15.0, step=1.0) / 100

# --- RUN ENGINE ---
df = run_projection(
    households=households,
    annual_premium=annual_premium,
    gov_subsidy_per_household=gov_subsidy,
    utilization_rate=utilization,
    avg_claim_cost=claim_cost,
    enrollment_growth=enrollment_growth,
    medical_inflation=medical_inflation,
    use_capitation=use_capitation,
    capitation_per_person=capitation_rate,
    index_premium=index_premium,
    premium_escalation=premium_escalation,
    formal_workers=formal_workers,
    avg_monthly_salary=avg_monthly_salary,
    cross_subsidy_share=cross_subsidy_share
)

# --- SOLVENCY VERDICT BANNER ---
final_year = df.iloc[-1]
trend_gap = (medical_inflation - premium_escalation) * 100

if final_year["Cumulative_Reserve_B"] >= 0 and final_year["Loss_Ratio_%"] <= 90:
    st.success(f"SOLVENT THROUGH 2030 — Positive reserve (TZS {final_year['Cumulative_Reserve_B']}B) and sustainable Loss Ratio ({final_year['Loss_Ratio_%']}%). Medical trend gap: {trend_gap:.1f}%/yr.")
elif final_year["Cumulative_Reserve_B"] >= 0:
    st.warning(f"AT RISK AFTER 2030 — Reserve is still positive (TZS {final_year['Cumulative_Reserve_B']}B), but 2030 Loss Ratio is tight ({final_year['Loss_Ratio_%']}%). Medical trend gap: {trend_gap:.1f}%/yr.")
else:
    st.error(f"DEFICIT BY 2030 — Projected cumulative shortfall of TZS {final_year['Cumulative_Reserve_B']}B (Loss Ratio: {final_year['Loss_Ratio_%']}%). Medical trend gap: {trend_gap:.1f}%/yr.")

# --- TOP KPI METRICS (YEAR 5: 2030) ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("2030 Revenue", f"TZS {final_year['Total_Revenue_B']}B")
col2.metric("2030 Claims", f"TZS {final_year['Total_Claims_B']}B")
col3.metric("2030 Loss Ratio", f"{final_year['Loss_Ratio_%']}%")
col4.metric("2030 Cumulative Reserve", f"TZS {final_year['Cumulative_Reserve_B']}B")

# --- CHARTS ---
st.subheader("5-Year Revenue vs. Claims (TZS Billions)")
st.line_chart(df.set_index("Year")[["Total_Revenue_B", "Total_Claims_B"]])

st.subheader("Cumulative Reserve Trajectory (TZS Billions)")
st.bar_chart(df.set_index("Year")[["Cumulative_Reserve_B"]])

# --- DATA TABLE & CSV DOWNLOAD ---
st.subheader("Detailed Projection Table")
st.dataframe(df, use_container_width=True)

csv = df.to_csv(index=False).encode("utf-8")
st.download_button("Download Projection as CSV", data=csv, file_name="bima_afya_projection.csv", mime="text/csv")