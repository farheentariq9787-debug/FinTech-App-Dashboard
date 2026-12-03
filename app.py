
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
h1 {
    color: #15395b;
}
h2, h3 {
    color: #24527a;
}
.metric-card {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("📈 Investment Robo Advisor")

st.markdown("""
### Intelligent Portfolio Planning and Investment Analysis

Build a personalized investment portfolio using your financial goals,
investment horizon, and risk tolerance.
""")

st.info(
    "This application provides educational investment projections "
    "and illustrative portfolio allocations. It does not guarantee returns."
)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.header("Investor Information")

investor_name = st.sidebar.text_input(
    "Investor Name",
    value="Investor"
)

currency = st.sidebar.selectbox(
    "Investment Currency",
    ["USD", "PKR", "EUR", "GBP", "INR"]
)

initial_investment = st.sidebar.number_input(
    "Initial Investment",
    min_value=0.0,
    value=10000.0,
    step=1000.0
)

monthly_investment = st.sidebar.number_input(
    "Monthly Investment",
    min_value=0.0,
    value=500.0,
    step=100.0
)

investment_years = st.sidebar.slider(
    "Investment Horizon (Years)",
    min_value=1,
    max_value=40,
    value=10
)

age = st.sidebar.slider(
    "Investor Age",
    min_value=18,
    max_value=80,
    value=30
)

risk_tolerance = st.sidebar.selectbox(
    "Risk Tolerance",
    [
        "Conservative",
        "Moderate",
        "Aggressive"
    ]
)

investment_goal = st.sidebar.selectbox(
    "Investment Objective",
    [
        "Wealth Creation",
        "Retirement Planning",
        "Capital Preservation",
        "Passive Income",
        "Education Planning"
    ]
)

# -----------------------------------
# PORTFOLIO ALLOCATION
# -----------------------------------

portfolio_data = {
    "Conservative": {
        "Stocks": 20,
        "Bonds": 50,
        "Gold": 15,
        "Cash": 15,
        "return": 5.0,
        "risk": 7.0
    },

    "Moderate": {
        "Stocks": 50,
        "Bonds": 30,
        "Gold": 10,
        "Cash": 10,
        "return": 7.0,
        "risk": 12.0
    },

    "Aggressive": {
        "Stocks": 75,
        "Bonds": 10,
        "Gold": 10,
        "Cash": 5,
        "return": 9.0,
        "risk": 18.0
    }
}

selected_portfolio = portfolio_data[risk_tolerance]

allocation = {
    "Stocks": selected_portfolio["Stocks"],
    "Bonds": selected_portfolio["Bonds"],
    "Gold": selected_portfolio["Gold"],
    "Cash": selected_portfolio["Cash"]
}

expected_return = selected_portfolio["return"]
estimated_risk = selected_portfolio["risk"]

# -----------------------------------
# INVESTMENT PROJECTION
# -----------------------------------

def calculate_investment(
    initial,
    monthly,
    annual_return,
    years
):
    monthly_rate = annual_return / 100 / 12
    total_months = years * 12

    values = []
    balance = initial

    for month in range(total_months + 1):

        if month > 0:
            balance = (
                balance * (1 + monthly_rate)
                + monthly
            )

        values.append({
            "Month": month,
            "Year": month / 12,
            "Portfolio Value": balance
        })

    return pd.DataFrame(values)


projection = calculate_investment(
    initial_investment,
    monthly_investment,
    expected_return,
    investment_years
)

# -----------------------------------
# INVESTMENT SUMMARY
# -----------------------------------

total_contribution = (
    initial_investment
    + monthly_investment * investment_years * 12
)

final_value = projection["Portfolio Value"].iloc[-1]

estimated_profit = final_value - total_contribution

# -----------------------------------
# MAIN DASHBOARD
# -----------------------------------

st.header("1. Investor Profile")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Investor", investor_name)
col2.metric("Age", f"{age} Years")
col3.metric("Risk Profile", risk_tolerance)
col4.metric("Investment Horizon", f"{investment_years} Years")

st.divider()

# -----------------------------------
# PORTFOLIO METRICS
# -----------------------------------

st.header("2. Investment Portfolio Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Initial Investment",
    f"{currency} {initial_investment:,.2f}"
)

col2.metric(
    "Monthly Investment",
    f"{currency} {monthly_investment:,.2f}"
)

col3.metric(
    "Expected Annual Return",
    f"{expected_return:.1f}%"
)

col4.metric(
    "Estimated Annual Risk",
    f"{estimated_risk:.1f}%"
)

st.caption(
    "Expected return and risk are illustrative assumptions, "
    "not forecasts or guarantees."
)

# -----------------------------------
# PORTFOLIO ALLOCATION
# -----------------------------------

st.header("3. Recommended Asset Allocation")

allocation_df = pd.DataFrame({
    "Asset": list(allocation.keys()),
    "Allocation (%)": list(allocation.values())
})

col1, col2 = st.columns(2)

with col1:

    fig = px.pie(
        allocation_df,
        names="Asset",
        values="Allocation (%)",
        hole=0.45,
        title="Portfolio Asset Allocation",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    st.subheader("Asset Allocation Details")

    allocation_display = allocation_df.copy()

    allocation_display["Investment Amount"] = (
        allocation_display["Allocation (%)"]
        / 100 * initial_investment
    )

    allocation_display["Investment Amount"] = (
        allocation_display["Investment Amount"].map(
            lambda x: f"{currency} {x:,.2f}"
        )
    )

    allocation_display["Allocation (%)"] = (
        allocation_display["Allocation (%)"].astype(str) + "%"
    )

    st.dataframe(
        allocation_display,
        use_container_width=True,
        hide_index=True
    )

# -----------------------------------
# GROWTH PROJECTION
# -----------------------------------

st.header("4. Investment Growth Projection")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Contributions",
    f"{currency} {total_contribution:,.2f}"
)

col2.metric(
    "Projected Portfolio Value",
    f"{currency} {final_value:,.2f}"
)

col3.metric(
    "Illustrative Investment Gain",
    f"{currency} {estimated_profit:,.2f}"
)

fig_growth = px.line(
    projection,
    x="Year",
    y="Portfolio Value",
    title="Projected Investment Growth",
    labels={
        "Year": "Investment Period (Years)",
        "Portfolio Value": f"Portfolio Value ({currency})"
    }
)

fig_growth.update_traces(
    line=dict(color="#168aad", width=3)
)

fig_growth.update_layout(
    hovermode="x unified"
)

st.plotly_chart(
    fig_growth,
    use_container_width=True
)

# -----------------------------------
# YEARLY PROJECTION TABLE
# -----------------------------------

st.subheader("Year-by-Year Investment Forecast")

yearly_projection = projection[
    projection["Month"] % 12 == 0
].copy()

yearly_projection["Portfolio Value"] = (
    yearly_projection["Portfolio Value"].round(2)
)

yearly_projection["Total Contributions"] = (
    initial_investment
    + monthly_investment * yearly_projection["Month"]
)

yearly_projection["Estimated Gain"] = (
    yearly_projection["Portfolio Value"]
    - yearly_projection["Total Contributions"]
)

yearly_projection = yearly_projection[
    [
        "Year",
        "Total Contributions",
        "Portfolio Value",
        "Estimated Gain"
    ]
]

st.dataframe(
    yearly_projection,
    use_container_width=True,
    hide_index=True
)

# -----------------------------------
# INVESTMENT RECOMMENDATIONS
# -----------------------------------

st.header("5. Robo Advisor Recommendations")

recommendations = {
    "Conservative": [
        "Prioritize capital preservation.",
        "Maintain a relatively high allocation to bonds.",
        "Consider diversified, high-quality fixed-income instruments.",
        "Maintain sufficient liquidity for emergencies.",
        "Review the portfolio periodically."
    ],

    "Moderate": [
        "Maintain a diversified balance of stocks and bonds.",
        "Consider broad-market equity index funds.",
        "Use gold as a potential diversification component.",
        "Continue regular monthly investments.",
        "Rebalance the portfolio periodically."
    ],

    "Aggressive": [
        "Focus on long-term capital appreciation.",
        "Consider diversified equity index funds.",
        "Prepare for substantial market fluctuations.",
        "Avoid reacting emotionally to short-term volatility.",
        "Maintain a long-term investment discipline."
    ]
}

for recommendation in recommendations[risk_tolerance]:
    st.markdown(f"- {recommendation}")

st.markdown(
    f"**Investment objective:** {investment_goal}"
)

# -----------------------------------
# RISK ANALYSIS
# -----------------------------------

st.header("6. Risk Assessment")

if risk_tolerance == "Conservative":

    st.success(
        "Your selected profile prioritizes capital preservation "
        "and relatively lower portfolio volatility."
    )

elif risk_tolerance == "Moderate":

    st.warning(
        "Your selected profile balances growth opportunities "
        "with moderate investment risk."
    )

else:

    st.error(
        "Your selected profile accepts higher market volatility "
        "in pursuit of potentially higher long-term growth."
    )

st.markdown("""
**Important Risk Considerations**

- Actual returns may differ significantly from projections.
- Equity markets can experience substantial losses.
- Bonds are subject to interest-rate and credit risks.
- Gold prices can fluctuate.
- Inflation and currency depreciation can reduce purchasing power.
- Past performance does not guarantee future performance.
""")

# -----------------------------------
# DOWNLOAD REPORT
# -----------------------------------

st.header("7. Download Investment Report")

report = f"""
INVESTMENT ROBO ADVISOR REPORT
================================

Date: {datetime.now().strftime('%Y-%m-%d')}

INVESTOR PROFILE
----------------
Investor: {investor_name}
Age: {age}
Risk Tolerance: {risk_tolerance}
Investment Goal: {investment_goal}
Investment Horizon: {investment_years} Years

INVESTMENT DETAILS
------------------
Currency: {currency}
Initial Investment: {initial_investment:,.2f}
Monthly Investment: {monthly_investment:,.2f}

PORTFOLIO ALLOCATION
--------------------
Stocks: {allocation['Stocks']}%
Bonds: {allocation['Bonds']}%
Gold: {allocation['Gold']}%
Cash: {allocation['Cash']}%

PROJECTED RESULTS
-----------------
Expected Annual Return: {expected_return}%
Estimated Annual Risk: {estimated_risk}%
Total Contributions: {total_contribution:,.2f}
Projected Portfolio Value: {final_value:,.2f}
Illustrative Investment Gain: {estimated_profit:,.2f}

DISCLAIMER
----------
This report is for educational purposes only.
It is not personalized financial advice.
Returns are hypothetical and not guaranteed.
Investments involve risks, including possible loss of capital.
"""

st.download_button(
    label="📥 Download Investment Report",
    data=report,
    file_name="investment_robo_advisor_report.txt",
    mime="text/plain"
)

csv_data = projection.to_csv(index=False)

st.download_button(
    label="📊 Download Growth Projection (CSV)",
    data=csv_data,
    file_name="investment_growth_projection.csv",
    mime="text/csv"
)

# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.markdown("""
### About This Application

This basic robo-advisor demonstrates automated portfolio
allocation, investment projections, and risk profiling.

**Disclaimer:** This application is an educational prototype.
It does not provide regulated investment advice, assess
individual financial circumstances comprehensively, or execute
financial transactions. Consult a qualified financial
professional before making investment decisions.
""")

st.caption("Investment Robo Advisor | Built with Python and Streamlit")

