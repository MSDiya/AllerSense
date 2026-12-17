
import streamlit as st
from PIL import Image, UnidentifiedImageError

from frontend.utils import (
    get_user_profile,
    display_user_allergies
)

st.title("Food Scanner")

st.write(
    "Upload a food ingredient label to check it "
    "against your saved allergy profile."
)

# Retrieve saved allergy profile
profile = get_user_profile()

# Display allergy profile
st.subheader("Your Allergy Profile")

if profile["name"]:

    st.write(f"**User:** {profile['name']}")

    st.write("**Selected Allergies:**")

    display_user_allergies(profile)

else:

    st.warning(
        "No allergy profile found. Please create one first."
    )

    st.page_link(
        "pages/2_Allergy_Profile.py",
        label="Create Allergy Profile",
        icon="👤"
    )

st.divider()

# Image upload section
st.subheader("Upload Food Ingredient Label")

uploaded_file = st.file_uploader(
    "Choose an ingredient label image",
    type=["jpg", "jpeg", "png"]
)

# Maximum allowed image size: 5 MB
MAX_FILE_SIZE = 5 * 1024 * 1024

if uploaded_file is not None:

    # Validate image size
    if uploaded_file.size > MAX_FILE_SIZE:

        st.error(
            "Image is too large! Please upload an image "
            "smaller than 5 MB."
        )

    elif uploaded_file.size == 0:

        st.error("The uploaded file is empty.")

    else:

        try:

            # Open and validate image
            image = Image.open(uploaded_file)

            # Check image format
            if image.format not in ["JPEG", "PNG"]:

                st.error("Unsupported image format.")

            else:

                # Display uploaded image
                st.success("Image uploaded successfully!")

                st.image(
                    image,
                    caption="Uploaded Ingredient Label",
                    use_container_width=True
                )

                # Image quality guidance
                if image.width < 300 or image.height < 200:

                    st.warning(
                        "This image has low dimensions. "
                        "Please upload a clearer image "
                        "for better text recognition."
                    )

                else:

                    st.info(
                        "Image validation completed. "
                        "The image is ready for the "
                        "OCR integration stage."
                    )

        except (
            UnidentifiedImageError,
            OSError,
            ValueError
        ):

            st.error(
                "Unable to read this image. "
                "Please upload a valid JPG or PNG image."
            )
