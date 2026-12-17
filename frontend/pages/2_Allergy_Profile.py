
import streamlit as st

from frontend.utils import (
    get_user_profile,
    save_user_profile,
    display_user_allergies
)

st.title("Allergy Profile")

st.write(
    "Create your profile to help identify "
    "potential food allergens."
)

# Retrieve existing user profile
profile = get_user_profile()

# Available allergies
allergy_options = [
    "Peanuts",
    "Tree Nuts",
    "Milk",
    "Eggs",
    "Soy",
    "Wheat",
    "Fish",
    "Shellfish",
    "Sesame"
]

# Profile form
with st.form("allergy_profile_form"):

    name = st.text_input(
        "Enter your name",
        value=profile["name"]
    )

    allergies = st.multiselect(
        "Select your allergies",
        options=allergy_options,
        default=profile["allergies"]
    )

    submitted = st.form_submit_button("Save Profile")

    if submitted:

        if not name.strip():

            st.error("Please enter your name.")

        else:

            save_user_profile(name, allergies)

            st.success(
                "Your allergy profile has been saved!"
            )

# Display saved profile
st.subheader("Saved Profile")

# Retrieve the latest saved information
saved_profile = get_user_profile()

if saved_profile["name"]:

    st.write("**Name:**", saved_profile["name"])

    st.write("**Selected Allergies:**")

    display_user_allergies(saved_profile)

else:

    st.info("You haven't created your profile yet.")
