import streamlit as st
import pandas as pd
import random

st.title("TA Allocation Matching Assistant")
st.markdown("This demo app ranks 10 applicants based on live-adjustable preferences and a new property's features.")

st.header("Step 1: Input New Property Features")
rent = st.number_input("Rent (£)", min_value=100, max_value=3000, value=950)
school_distance = st.slider("Distance to School (km)", 0.0, 5.0, 0.3, step=0.1)
accessible = st.selectbox("Wheelchair Accessible", ["Yes", "No"])
park_distance = st.slider("Distance to Park (km)", 0.0, 5.0, 2.0, step=0.1)
transport_distance = st.slider("Distance to Public Transport (km)", 0.0, 5.0, 0.4, step=0.1)
healthcare_distance = st.slider("Distance to Healthcare (km)", 0.0, 5.0, 1.0, step=0.1)
supermarket_distance = st.slider("Distance to Supermarket (km)", 0.0, 5.0, 0.5, step=0.1)
bank_distance = st.slider("Distance to Bank/ATM (km)", 0.0, 5.0, 0.8, step=0.1)
place_of_worship = st.selectbox("Place of Worship Nearby", ["Yes", "No"])
community_services = st.selectbox("Community Services Nearby", ["Yes", "No"])
safety_score = st.slider("Safety Score (0=Low, 1=High)", 0.0, 1.0, 0.6, step=0.1)

# Normalize property features to scores
property_features = {
    "Affordability": 1.0 if rent <= 1000 else 0.5 if rent <= 1200 else 0.0,
    "Accessibility": 1.0 if accessible == "Yes" else 0.0,
    "School": 1.0 if school_distance <= 1 else 0.5 if school_distance <= 2 else 0.0,
    "Parks": 1.0 if park_distance <= 1 else 0.5 if park_distance <= 2 else 0.0,
    "Transport": 1.0 if transport_distance <= 0.5 else 0.5 if transport_distance <= 1.0 else 0.0,
    "Healthcare": 1.0 if healthcare_distance <= 1 else 0.5 if healthcare_distance <= 2 else 0.0,
    "Supermarket": 1.0 if supermarket_distance <= 0.5 else 0.5 if supermarket_distance <= 1.0 else 0.0,
    "Bank": 1.0 if bank_distance <= 1 else 0.5 if bank_distance <= 2 else 0.0,
    "Worship": 1.0 if place_of_worship == "Yes" else 0.0,
    "Community": 1.0 if community_services == "Yes" else 0.0,
    "Safety": safety_score
}

st.header("Step 2: Set Preference Weights for Each Applicant")
criteria = list(property_features.keys())

applicants = []
for i in range(1, 11):
    st.subheader(f"Applicant {i}")
    name = f"Applicant {i}"
    preferences = {}
    cols = st.columns(len(criteria))
    for idx, crit in enumerate(criteria):
        preferences[crit] = cols[idx].slider(f"{crit} (Weight)", 0.0, 1.0, round(random.uniform(0.3, 1.0), 1), key=f"{name}_{crit}")
    applicants.append({"Name": name, **preferences})

# Calculate score = sum(weight * feature score)
results = []
for applicant in applicants:
    score = sum(applicant[crit] * property_features[crit] for crit in criteria)
    results.append({"Name": applicant["Name"], **{crit: applicant[crit] for crit in criteria}, "Total Score": round(score, 2)})

# Display ranked applicants
st.header("Step 3: Ranked Applicants")
df = pd.DataFrame(results).sort_values("Total Score", ascending=False).reset_index(drop=True)
st.dataframe(df)

st.success(f"Top Recommendation: {df.iloc[0]['Name']} (Score: {df.iloc[0]['Total Score']})")
