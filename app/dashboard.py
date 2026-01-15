import streamlit as st
import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "processed", "user_segments_actions.csv")

st.set_page_config(page_title="Churn Decision Dashboard", layout="wide")

st.title("User Engagement & Churn Decision System")
st.markdown("Interactive dashboard for churn risk monitoring and retention strategy planning.")


#load data
@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    return df

df = load_data()

SEGMENT_MAP = {
    0: "Power Users",
    1: "Low-Engagement Long-Term Users",
    2: "Growth Users",
    3: "New At-Risk Users"
}

df["segment_name"] = df["segment"].map(SEGMENT_MAP)

#kpi section
st.header("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

total_users = len(df)
high_risk_pct = (df["risk_level"] == "High").mean() * 100
avg_tenure = df["tenure"].mean()
avg_features = df["num_features_used"].mean()

col1.metric("Total Users", total_users)
col2.metric("High Risk Users (%)", f"{high_risk_pct:.1f}%")
col3.metric("Avg Tenure (months)", f"{avg_tenure:.1f}")
col4.metric("Avg Features Used", f"{avg_features:.1f}")

#risk distribution
st.header("Churn Risk Distribution")

risk_counts = df["risk_level"].value_counts()
st.bar_chart(risk_counts)

#segment distribution
st.header("User Segments")

segment_counts = df["segment_name"].value_counts()
st.bar_chart(segment_counts)

#decision engine view
st.header("Recommended Actions")

st.header("🎯 Recommended Actions")

action_counts = df["recommended_action"].value_counts()
st.bar_chart(action_counts)

display_table = df[
    ["segment_name", "risk_level", "recommended_action"]
].rename(columns={
    "segment_name": "User Segment",
    "risk_level": "Risk Level",
    "recommended_action": "Recommended Action"
})

st.dataframe(display_table.head(30), use_container_width=True)

display_table = display_table.sort_values(by="Risk Level", ascending=False)


#user explorer view
st.header("User Explorer")

user_id = st.slider("Select User Index", 0, len(df)-1, 0)

user = df.iloc[user_id]

st.subheader("Selected User Profile")

st.write({
    "Tenure": int(user["tenure"]),
    "Monthly Charges": round(user["monthly_charges"],1),
    "Features Used": int(user["num_features_used"]),
    "Segment": user["segment_name"],
    "Churn Risk": round(user["churn_risk"],2),
    "Risk Level": user["risk_level"],
    "Recommended Action": user["recommended_action"]
})

st.sidebar.header("Filters")

risk_filter = st.sidebar.multiselect(
    "Risk Level",
    df["risk_level"].unique(),
    default=df["risk_level"].unique()
)

segment_filter = st.sidebar.multiselect(
    "Segment",
    df["segment"].unique(),
    default=df["segment"].unique()
)

filtered_df = df[
    (df["risk_level"].isin(risk_filter)) &
    (df["segment"].isin(segment_filter))
]

