
import streamlit as st
from datetime import date
import calendar

st.set_page_config(
    page_title="Age Calculator",
    page_icon="🎂",
    layout="centered"
)

st.title("🎂 Age Calculator")
st.write("Calculate your exact age in years, months and days.")
st.divider()

today = date.today()

# Date of Birth
birth_date = st.date_input(
    "📅 Select your Date of Birth",
    value=date(2006, 8, 15),
    min_value=date(1900, 1, 1),
    max_value=today,
    format="DD-MM-YYYY"
)

# Optional calculation date
use_custom_date = st.checkbox(
    "Calculate age up to a specific date (optional)"
)

if use_custom_date:
    end_date = st.date_input(
        "📅 Select the date up to which you want to calculate",
        value=today,
        min_value=birth_date,
        format="DD-MM-YYYY"
    )
else:
    end_date = today

if st.button("Calculate Age", type="primary",
             use_container_width=True):

    if end_date < birth_date:
        st.error("Calculation date cannot be before Date of Birth.")

    else:
        years = end_date.year - birth_date.year
        months = end_date.month - birth_date.month
        days = end_date.day - birth_date.day

        if days < 0:
            months -= 1
            previous_month = (
                end_date.month - 1
                if end_date.month > 1 else 12
            )
            previous_year = (
                end_date.year
                if end_date.month > 1
                else end_date.year - 1
            )
            days += calendar.monthrange(
                previous_year, previous_month
            )[1]

        if months < 0:
            years -= 1
            months += 12

        st.success("Age calculated successfully!")

        st.subheader("Your Exact Age")

        col1, col2, col3 = st.columns(3)
        col1.metric("Years", years)
        col2.metric("Months", months)
        col3.metric("Days", days)

        st.divider()

        st.write("**Date of Birth:**",
                birth_date.strftime("%d-%m-%Y"))
        st.write("**Age calculated up to:**",
                end_date.strftime("%d-%m-%Y"))

st.caption("Developed using Python and Streamlit")
