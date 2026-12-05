

import streamlit as st

st.set_page_config(
    page_title="AllerSense",
    page_icon="🥗",
    layout="centered"
)

st.title("🥗 Welcome to AllerSense!")

st.header("Your Personal Food Safety Assistant")

st.write(
    "AllerSense helps users identify potential "
    "food allergens through AI-powered food analysis."
)

st.markdown("---")

st.subheader("What can you do with AllerSense?")

st.write("👤 Create your personal allergy profile")
st.write("📷 Upload food images for scanning")
st.write("🔍 Identify potential allergens")
st.write("📋 Review your previous scans")

st.info(
    "Navigate through the sidebar to explore "
    "the different sections of AllerSense."
)

st.markdown("---")

st.caption("AllerSense | Member 3 - Application, Cloud and Visualization")
