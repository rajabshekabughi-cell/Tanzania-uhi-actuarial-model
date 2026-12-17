import pandas as pd

def run_projection(
    households=100_000,
    annual_premium=150_000,
    avg_household_size=5,
    gov_subsidy_per_household=0,
    utilization_rate=1.8,
    avg_claim_cost=25_000,
    admin_expense_rate=0.10,
    enrollment_growth=0.15,
    medical_inflation=0.08,
    use_capitation=False,
    capitation_per_person=24_000,
    index_premium=False,
    premium_escalation=0.05,
    formal_workers=0,
    avg_monthly_salary=600_000,
    payroll_rate=0.06,
    cross_subsidy_share=0.15,
    years=5
):
    results = []
    cumulative_reserve = 0

    for i in range(years):
        year = 2026 + i

        # Compound enrollment and medical costs over time
        current_households = households * ((1 + enrollment_growth) ** i)
        current_lives = current_households * avg_household_size
        current_claim_cost = avg_claim_cost * ((1 + medical_inflation) ** i)
        current_capitation = capitation_per_person * ((1 + medical_inflation) ** i)

        # Premium: either frozen or indexed annually
        if index_premium:
            current_premium = annual_premium * ((1 + premium_escalation) ** i)
        else:
            current_premium = annual_premium

        # Revenue components
        premium_rev = current_households * current_premium
        subsidy_rev = current_households * gov_subsidy_per_household
        cross_subsidy_rev = (
            formal_workers
            * (avg_monthly_salary * 12)
            * payroll_rate
            * cross_subsidy_share
        )
        total_revenue = premium_rev + subsidy_rev + cross_subsidy_rev

        # Claims: Capitation vs. Fee-for-Service
        if use_capitation:
            total_claims = current_lives * current_capitation
        else:
            total_claims = current_lives * utilization_rate * current_claim_cost

        # Expenses & balance (10% admin rate applied to total pooled revenue)
        admin_expenses = total_revenue * admin_expense_rate
        annual_balance = total_revenue - (total_claims + admin_expenses)
        cumulative_reserve += annual_balance
        loss_ratio = (total_claims / total_revenue) * 100 if total_revenue > 0 else 0

        results.append({
            "Year": year,
            "Households": int(round(current_households)),
            "Premium_TZS": int(round(current_premium)),
            "Cross_Subsidy_B": round(cross_subsidy_rev / 1e9, 2),
            "Total_Revenue_B": round(total_revenue / 1e9, 2),
            "Total_Claims_B": round(total_claims / 1e9, 2),
            "Loss_Ratio_%": round(loss_ratio, 1),
            "Annual_Balance_B": round(annual_balance / 1e9, 2),
            "Cumulative_Reserve_B": round(cumulative_reserve / 1e9, 2)
        })

    return pd.DataFrame(results)

if __name__ == "__main__":
    print("=== SCENARIO 3: CAPITATION + 5% PREMIUM INDEXING ===")
    df_indexed = run_projection(
        use_capitation=True,
        capitation_per_person=24_000,
        index_premium=True,
        premium_escalation=0.05
    )
    print(df_indexed.to_string(index=False))