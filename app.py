
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="wide"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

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
div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# TITLE
# ----------------------------------

st.title("⚖️ BMI Calculator")

st.markdown("""
### Body Mass Index Assessment Application

Calculate your Body Mass Index (BMI), understand your BMI
category, and explore general health information.
""")

st.info(
    "BMI is a screening measure and does not independently "
    "diagnose health conditions."
)

# ----------------------------------
# SIDEBAR INPUTS
# ----------------------------------

st.sidebar.header("Personal Information")

name = st.sidebar.text_input(
    "Full Name",
    value="User"
)

age = st.sidebar.number_input(
    "Age (Years)",
    min_value=2,
    max_value=120,
    value=25
)

gender = st.sidebar.selectbox(
    "Gender",
    ["Male", "Female", "Other", "Prefer not to say"]
)

unit = st.sidebar.selectbox(
    "Measurement System",
    ["Metric (kg/cm)", "Imperial (lbs/inches)"]
)

# ----------------------------------
# BODY MEASUREMENTS
# ----------------------------------

st.header("1. Enter Your Measurements")

col1, col2 = st.columns(2)

if unit == "Metric (kg/cm)":

    with col1:
        weight = st.number_input(
            "Weight (kg)",
            min_value=1.0,
            max_value=500.0,
            value=70.0,
            step=0.5
        )

    with col2:
        height = st.number_input(
            "Height (cm)",
            min_value=50.0,
            max_value=250.0,
            value=170.0,
            step=0.5
        )

    height_m = height / 100
    weight_kg = weight

else:

    with col1:
        weight = st.number_input(
            "Weight (lbs)",
            min_value=2.0,
            max_value=1100.0,
            value=154.0,
            step=1.0
        )

    with col2:
        height = st.number_input(
            "Height (inches)",
            min_value=20.0,
            max_value=100.0,
            value=67.0,
            step=0.5
        )

    weight_kg = weight * 0.45359237
    height_m = height * 0.0254

# ----------------------------------
# BMI CALCULATION
# ----------------------------------

bmi = weight_kg / (height_m ** 2)

# ----------------------------------
# BMI CLASSIFICATION
# ----------------------------------

def classify_bmi(value):

    if value < 18.5:
        return "Underweight", "blue"

    elif value < 25:
        return "Normal Weight", "green"

    elif value < 30:
        return "Overweight", "orange"

    else:
        return "Obesity", "red"


category, color = classify_bmi(bmi)

# ----------------------------------
# CALCULATE HEALTHY WEIGHT RANGE
# ----------------------------------

minimum_weight = 18.5 * height_m ** 2
maximum_weight = 24.9 * height_m ** 2

# ----------------------------------
# RESULTS
# ----------------------------------

st.divider()

st.header("2. Your BMI Results")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Your BMI",
    f"{bmi:.2f}"
)

col2.metric(
    "BMI Category",
    category
)

col3.metric(
    "Age",
    f"{age} Years"
)

# ----------------------------------
# CATEGORY MESSAGE
# ----------------------------------

if age < 18:
    st.warning(
        "Adult BMI categories are not appropriate for children "
        "and teenagers. BMI-for-age percentiles should be used "
        "with age- and sex-specific growth charts."
    )

elif age >= 65:
    st.info(
        "BMI is only one screening measure in older adults. "
        "Health assessment should also consider muscle mass, "
        "nutrition, and other clinical factors."
    )

elif category == "Underweight":
    st.info(
        "Your BMI is below the standard adult healthy-weight range. "
        "Consider discussing nutrition and health with a healthcare professional."
    )

elif category == "Normal Weight":
    st.success(
        "Your BMI is within the standard adult healthy-weight range."
    )

elif category == "Overweight":
    st.warning(
        "Your BMI is above the standard adult healthy-weight range. "
        "Consider reviewing lifestyle and health factors."
    )

else:
    st.error(
        "Your BMI is in the adult obesity category. "
        "Consider discussing your health and appropriate next steps "
        "with a healthcare professional."
    )

# ----------------------------------
# BMI VISUALIZATION
# ----------------------------------

st.header("3. BMI Category Visualization")

fig = go.Figure()

categories = [
    ("Underweight", 0, 18.5, "#3498db"),
    ("Normal", 18.5, 25, "#2ecc71"),
    ("Overweight", 25, 30, "#f39c12"),
    ("Obesity", 30, 45, "#e74c3c")
]

for label, start, end, bar_color in categories:

    fig.add_trace(
        go.Bar(
            x=[end - start],
            y=["BMI Range"],
            base=start,
            orientation="h",
            name=label,
            marker_color=bar_color,
            hovertemplate=(
                f"{label}: {start}–{end}"
                "<extra></extra>"
            )
        )
    )

fig.add_vline(
    x=bmi,
    line_width=4,
    line_dash="dash",
    line_color="black",
    annotation_text=f"Your BMI: {bmi:.2f}",
    annotation_position="top"
)

fig.update_layout(
    barmode="stack",
    xaxis=dict(
        title="Body Mass Index",
        range=[0, 45]
    ),
    yaxis=dict(
        showticklabels=False
    ),
    height=230,
    legend_title="BMI Categories"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ----------------------------------
# HEALTHY WEIGHT RANGE
# ----------------------------------

st.header("4. Healthy Weight Range")

col1, col2 = st.columns(2)

col1.metric(
    "Lower Reference Weight",
    f"{minimum_weight:.1f} kg"
)

col2.metric(
    "Upper Reference Weight",
    f"{maximum_weight:.1f} kg"
)

st.caption(
    "This range uses the standard adult BMI reference interval "
    "of 18.5–24.9 and is not a personalized weight target."
)

# ----------------------------------
# BMI CLASSIFICATION TABLE
# ----------------------------------

st.header("5. BMI Classification Guide")

bmi_table = pd.DataFrame({
    "Category": [
        "Underweight",
        "Normal Weight",
        "Overweight",
        "Obesity"
    ],
    "BMI Range": [
        "Below 18.5",
        "18.5 – 24.9",
        "25.0 – 29.9",
        "30.0 or above"
    ]
})

st.dataframe(
    bmi_table,
    use_container_width=True,
    hide_index=True
)

# ----------------------------------
# BMI REPORT
# ----------------------------------

st.header("6. Download Your BMI Report")

report = f"""
BMI CALCULATOR REPORT
============================

Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}

PERSONAL INFORMATION
----------------------------
Name: {name}
Age: {age}
Gender: {gender}

BODY MEASUREMENTS
----------------------------
Weight: {weight_kg:.2f} kg
Height: {height_m:.2f} meters

BMI RESULTS
----------------------------
BMI: {bmi:.2f}
Category: {category}

REFERENCE WEIGHT RANGE
----------------------------
Lower Reference: {minimum_weight:.2f} kg
Upper Reference: {maximum_weight:.2f} kg

DISCLAIMER
----------------------------
BMI is a screening measure, not a diagnosis.
Adult BMI classifications are not appropriate for children
and teenagers. Consult a healthcare professional for
individual health assessment.
"""

st.download_button(
    label="📥 Download BMI Report",
    data=report,
    file_name="BMI_Report.txt",
    mime="text/plain"
)

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.markdown("""
### About BMI

Body Mass Index is calculated by dividing weight in kilograms
by height in meters squared.

Formula:

BMI = Weight (kg) / Height (m)²

**Disclaimer:** This application is intended for educational
and informational purposes. BMI does not measure body fat
directly and should not be used as the sole measure of health.
""")

st.caption(
    "BMI Calculator | Developed using Python and Streamlit"
)

