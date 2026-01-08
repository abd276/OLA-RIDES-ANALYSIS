import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Ola Ride Insights",
    page_icon="🚖",
    layout="wide"
)

st.markdown(
    """
    <style>
    /* Reduce metric VALUE font size */
    div[data-testid="stMetricValue"] {
        font-size: 22px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_excel("OLA_DataSet.xlsx")

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚖 Ola Ride Insights")
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Data Explorer", "Insights"]
)

# ---------------- HOME PAGE ----------------
if page == "Home":
    st.title("🚖 Ola Ride Insights Project")

    st.markdown("""
    ### Project Overview
    This project analyzes Ola ride booking data to extract meaningful business insights.
    The analysis focuses on booking trends, revenue patterns, cancellation reasons,
    and customer & driver ratings using **SQL, Power BI, and Streamlit**.
    """)

    st.markdown("### Tools Used")
    st.write("- SQL for data querying")
    st.write("- Power BI for dashboard & visualization")
    st.write("- Streamlit for interactive web application")

# ---------------- DATA EXPLORER ----------------
elif page == "Data Explorer":
    st.title("📊 Data Explorer")

    col1, col2 = st.columns(2)

    with col1:
        vehicle = st.selectbox(
            "Select Vehicle Type",
            df["Vehicle Type"].unique()
        )

    with col2:
        payment = st.selectbox(
            "Select Payment Method",
            df["Payment Method"].unique()
        )

    filtered_df = df[
        (df["Vehicle Type"] == vehicle) &
        (df["Payment Method"] == payment)
    ]

    st.subheader("Filtered Ride Data")
    st.dataframe(filtered_df, use_container_width=True)

# ---------------- INSIGHTS PAGE ----------------
elif page == "Insights":
    st.title("📈 Key Business Insights")

    total_rides = df.shape[0]
    total_revenue = df["Booking Value"].sum()
    avg_customer_rating = df["Customer Rating"].mean()
    avg_driver_rating = df["Driver Rating"].mean()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rides", total_rides)
    col2.metric("Total Revenue", f"₹ {total_revenue:,.2f}")
    col3.metric("Avg Customer Rating", round(avg_customer_rating, 2))
    col4.metric("Avg Driver Rating", round(avg_driver_rating, 2))

    st.markdown("### Observations")
    st.write("- Evening hours show higher ride demand")
    st.write("- UPI is the most preferred payment method")
    st.write("- Prime Sedan has higher average ratings")
    st.write("- Cancellations are mainly due to customer reasons")

