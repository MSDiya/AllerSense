
import streamlit as st

st.title("📷 Food Scanner")

st.write("Upload a food image to get started.")

uploaded_file = st.file_uploader(
    "Choose a food image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    st.image(
        uploaded_file,
        caption="Uploaded Food Image",
        use_container_width=True
    )

    st.success("Image uploaded successfully!")

    st.info(
        "AI allergen detection will be integrated here later."
    )
