
import streamlit as st

st.title("Scan History")

st.write(
    "View your previous food ingredient scans "
    "and their allergen analysis results."
)

# Sample scan history records
# These are demonstration records, not actual scan results.

scan_history = [
    {
        "food_name": "Chocolate Biscuits",
        "date": "15 December 2026",
        "allergens": ["Milk", "Soy"],
        "result": "Potential Allergen Match"
    },
    {
        "food_name": "Peanut Butter",
        "date": "14 December 2026",
        "allergens": ["Peanuts"],
        "result": "Potential Allergen Match"
    },
    {
        "food_name": "Plain Rice Crackers",
        "date": "12 December 2026",
        "allergens": [],
        "result": "No Match Found"
    },
    {
        "food_name": "Wheat Bread",
        "date": "10 December 2026",
        "allergens": ["Wheat"],
        "result": "Potential Allergen Match"
    }
]

st.info(
    "The following are sample demonstration records. "
    "Actual scan history will be connected during "
    "database integration."
)

st.divider()

# Display total scans
total_scans = len(scan_history)

st.metric(
    label="Total Sample Scans",
    value=total_scans
)

st.divider()

# Display scan records
st.subheader("Previous Scans")

if scan_history:

    for index, scan in enumerate(scan_history, start=1):

        with st.expander(
            f"{index}. {scan['food_name']} - {scan['date']}"
        ):

            st.write("**Food Item:**", scan["food_name"])

            st.write("**Scan Date:**", scan["date"])

            st.write("**Detected Allergen Matches:**")

            if scan["allergens"]:

                for allergen in scan["allergens"]:
                    st.write(f"- {allergen}")

            else:
                st.write("No potential allergen matches in this sample.")

            st.write("**Analysis Result:**")

            if scan["result"] == "Potential Allergen Match":

                st.warning(scan["result"])

            else:

                st.success(scan["result"])

else:

    st.info("No scan records available.")

st.divider()

st.caption(
    "Note: These demonstration results are not "
    "based on actual ingredient analysis and "
    "should not be used to determine food safety."
)
