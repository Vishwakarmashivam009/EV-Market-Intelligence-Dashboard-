import streamlit as st
import pandas as pd

st.markdown(
    """
          <h1 style='color: green; text-align: center;'>
           🚗 Electric Vehicle Market 
            Intelligence Dashboard
            </h1>
    """,
    unsafe_allow_html=True
) 

st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.markdown("""
<div style='padding:20px;
            border-radius:10px;
            background-color:#E8F5E9;
            border-left:6px solid #2E8B57;'>

<h3 style='color:#2E8B57;'>🌱 Driving the Future of Sustainable Transportation</h3>

This dashboard combines multiple EV-related datasets to provide
insights into market growth, infrastructure expansion, consumer
behavior, and industry trends.

</div>
""", unsafe_allow_html=True)



st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)



st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Countries", "25+")

with col2:
    st.metric("EV Brands", "10+")

with col3:
    st.metric("Years Covered", "2018-2025")

with col4:
    st.metric("Datasets", "5")  



st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.markdown("""
### Project Overview

The Electric Vehicle Market Intelligence Dashboard provides a comprehensive analysis of the global EV industry using real-world datasets related to vehicle sales, charging infrastructure, fuel prices, and online search behavior.""")


st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.subheader("📂 Datasets Included")

st.markdown("""
- 🚘 EV Sales Dataset (`ev_sales_brands.csv`)
- 🔋 EV Charging Infrastructure Dataset (`ev_charging_monthly.csv`)
- ⛽ Fuel Price Dataset (`fuel_prices_monthly.csv`)
- 📈 Google Search Trends Dataset (`ev_trends_monthly.csv`)
- 🌍 EV Market Dataset (`ev_market_master.csv`)
""")


st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.subheader("Dashboard page Navigation")
col1, col2 = st.columns(2)

with col1:
    st.page_link(
        "pages/Sales_dashboard.py",
        label="📊 EV Sales Analysis",
        icon="📊"
    )

    st.page_link(
        "pages/ev_charginh_dashboard.py",
        label="🔋 Charging Infrastructure",
        icon="🔋"
    )

with col2:
    st.page_link(
        "pages/fuel_price_dashboard.py",
        label="⛽ Fuel Price Analysis",
        icon="⛽"
    )

    st.page_link(
        "pages/ev_trends_dashboard.py",
        label="📈 Search Trends Analysis",
        icon="📈"
    )

st.page_link(
    "pages/market_dashboard.py",
    label="🌍 Market Insights",
    icon="🌍"
) 


st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.success("""
💡 Did You Know?

Countries with stronger charging infrastructure generally experience
faster EV adoption and higher consumer confidence in electric mobility.
""")  


st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.subheader("🔄 Analysis Workflow")

st.markdown("""
Data Collection
⬇️

Data Cleaning & Transformation
⬇️

Exploratory Data Analysis
⬇️

Interactive Visualizations
⬇️

Business Insights & Recommendations
""") 


st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)

st.subheader("🛠️ Technologies Used")

st.markdown("""
- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Jupyter Notebook
""")


st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)


st.subheader("📊 Key Insights & Recommendations")

col1, col2 = st.columns(2)


with col1:
    st.markdown("""
    ### 🔍 Key Insights

    ✅ EV sales have shown consistent growth across major markets, indicating increasing adoption of electric mobility.

    ✅ Countries with stronger charging infrastructure generally record higher EV sales and adoption rates.

    ✅ A small number of leading brands dominate the EV market, while competition continues to increase.

    ✅ Rising fuel prices appear to encourage consumers to consider electric vehicles as an alternative.

    ✅ Consumer search interest in EVs continues to grow, reflecting increasing awareness and market demand.

    ✅ Fast-charging infrastructure is expanding rapidly to support long-distance and urban EV usage.
    """)


with col2:
    st.markdown("""
    ### 💡 Recommendations

    🚀 Expand charging infrastructure in regions with growing EV demand.

    🚀 Increase investment in fast-charging stations to improve user convenience.

    🚀 Focus marketing efforts on countries showing high search interest and adoption growth.

    🚀 Use consumer trend data to identify emerging EV markets and opportunities.

    🚀 Continue government incentives and policy support to accelerate EV adoption.

    🚀 Promote awareness of EV cost savings and environmental benefits to attract new buyers.
    """) 

st.markdown("""
<hr style="height:3px;border:none;color:#2E8B57;background-color:#2E8B57;">
""", unsafe_allow_html=True)