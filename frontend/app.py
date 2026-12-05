import streamlit as st

st.title("🥗 Welcome to AllerSense!")

st.subheader("AI-Powered Food Allergen Detection")

st.write(
    "Your personal assistant for identifying "
    "potential food allergens."
)

st.success("Streamlit is working successfully!")

st.info("Member 3 - Application, Cloud and Visualization")

name = st.text_input("Enter your name")

if name:
    st.write(f"Hello, {name}! Welcome to AllerSense.")