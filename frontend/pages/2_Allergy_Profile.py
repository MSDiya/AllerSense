
import streamlit as st

st.title("👤 My Allergy Profile")

st.write("Tell us about your food allergies.")

name = st.text_input("Your Name")

st.subheader("Select Your Allergies")

allergies = st.multiselect(
    "Choose all that apply:",
    [
        "Peanuts",
        "Milk",
        "Eggs",
        "Soy",
        "Wheat",
        "Tree Nuts",
        "Fish",
        "Shellfish"
    ]
)

if st.button("Save Profile"):
    if name and allergies:
        st.success("Your allergy profile has been saved!")
        st.write("Name:", name)
        st.write("Selected allergies:", allergies)
    elif not name:
        st.warning("Please enter your name.")
    else:
        st.warning("Please select at least one allergy.")
