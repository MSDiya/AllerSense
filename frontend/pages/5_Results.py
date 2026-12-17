
import streamlit as st

from frontend.utils import get_user_profile


st.title("Food Scan Results")

st.caption("Review extracted ingredients and potential allergen matches.")

# Clearly identify this as demonstration data
st.info(
    "DEMONSTRATION MODE: The results displayed below are sample data. "
    "Actual OCR extraction and allergen detection have not yet been integrated."
)

# Retrieve the user's allergy profile
profile = get_user_profile()

st.subheader("Your Allergy Profile")

if profile["name"]:
    st.write(f"**Name:** {profile['name']}")

if profile["allergies"]:
    st.write("**Selected allergies:**")
    for allergy in profile["allergies"]:
        st.write(f"- {allergy}")
else:
    st.warning("No allergies have been selected in your profile.")

st.divider()

# Sample product information
st.subheader("Scanned Product")

st.write("**Product name:** Chocolate Biscuits")
st.write("**Scan status:** Demonstration record")

# Sample OCR output
st.subheader("Extracted Ingredient Text")

sample_ocr_text = """
Wheat flour, Sugar, Cocoa powder,
Milk solids, Vegetable oil,
Soy lecithin, Raising agents and Salt.
"""

st.text_area(
    "Sample OCR output",
    value=sample_ocr_text.strip(),
    height=120,
    disabled=True
)

st.caption(
    "This is illustrative text, not text extracted from an uploaded image."
)

st.divider()

# Sample processed ingredients
st.subheader("Processed Ingredients")

sample_ingredients = [
    "Wheat flour",
    "Sugar",
    "Cocoa powder",
    "Milk solids",
    "Vegetable oil",
    "Soy lecithin",
    "Raising agents",
    "Salt"
]

for ingredient in sample_ingredients:
    st.write(f"- {ingredient}")

st.divider()

# Sample allergen matches
st.subheader("Potential Allergen Matches")

st.warning(
    "The following are illustrative sample matches. "
    "They have not been calculated using your allergy profile."
)

sample_matches = [
    {
        "ingredient": "Milk solids",
        "allergen": "Milk",
        "reason": "Milk is declared in the sample ingredient text."
    },
    {
        "ingredient": "Soy lecithin",
        "allergen": "Soy",
        "reason": "Soy is declared in the sample ingredient text."
    }
]

for match in sample_matches:
    with st.expander(
        f"Potential match: {match['allergen']}"
    ):
        st.write(f"**Ingredient:** {match['ingredient']}")
        st.write(f"**Reason:** {match['reason']}")

st.divider()

# OCR quality warning
st.subheader("Image and OCR Quality")

st.warning(
    "Always verify the original packaging. OCR can misread, "
    "omit or incorrectly recognise ingredients."
)

st.info(
    "An unclear or incomplete ingredient extraction must not "
    "be treated as evidence that a product is allergen-free."
)

st.divider()

st.caption(
    "AllerSense | Demonstration Results Interface"
)
