
import streamlit as st


def get_user_profile():
    """
    Initialise and retrieve the user's allergy profile.
    """

    if "user_profile" not in st.session_state:

        st.session_state.user_profile = {
            "name": "",
            "allergies": []
        }

    return st.session_state.user_profile


def save_user_profile(name, allergies):
    """
    Save the user's name and selected allergies.
    """

    st.session_state.user_profile = {
        "name": name.strip(),
        "allergies": allergies
    }


def display_user_allergies(profile):
    """
    Display the user's saved allergy information.
    """

    if profile["allergies"]:

        for allergy in profile["allergies"]:
            st.write(f"- {allergy}")

    else:

        st.info("No allergies selected.")
