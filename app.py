import streamlit as st
import random
import datetime

st.set_page_config(page_title="DataCore Dashboard", layout="wide")

st.title("📊 DataCore Business Dashboard")

st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Reports", "Settings"])

if page == "Dashboard":
    st.subheader("Today's Overview")

    col1, col2, col3 = st.columns(3)

    sales = random.randint(1000, 5000)
    customers = random.randint(50, 200)
    profit = random.randint(500, 3000)

    col1.metric("💰 Sales", f"${sales}")
    col2.metric("👥 Customers", customers)
    col3.metric("📈 Profit", f"${profit}")

    st.line_chart({
        "Sales": [random.randint(1000,5000) for _ in range(7)],
        "Profit": [random.randint(500,3000) for _ in range(7)]
    })

elif page == "Reports":
    st.subheader("Weekly Report")

    data = {
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Sales": [random.randint(1000,5000) for _ in range(7)]
    }

    st.bar_chart(data, x="Day", y="Sales")

elif page == "Settings":
    st.subheader("Settings")
    name = st.text_input("Business Name")
    if name:
        st.success(f"Business name updated to: {name}")

st.sidebar.markdown("---")
st.sidebar.info("DataCore v1.0")
