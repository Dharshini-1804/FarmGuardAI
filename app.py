
import streamlit as st
from PIL import Image
from src.predict import predict_image, get_crop_name
from src.disease_info import DISEASE_INFO

st.set_page_config(
    page_title="FarmGuardAI",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 FarmGuardAI")
st.subheader("AI-Powered Plant Disease Detection")

st.write(
    "Upload a leaf image to identify possible plant diseases."
)

st.info("Supported crops: Apple, Corn, Pepper, Potato and Tomato")

# User selects the crop
selected_crop = st.selectbox(
    "Select your crop",
    ["Not sure", "Apple", "Corn", "Pepper", "Potato", "Tomato"]
)

uploaded_file = st.file_uploader(
    "Upload a plant leaf image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Plant Leaf",
            use_container_width=True
        )

        if st.button("Predict Disease", type="primary"):

            with st.spinner("Analyzing image..."):
                disease, confidence = predict_image(image)

            predicted_crop = get_crop_name(disease)

            st.success("Prediction completed!")

            st.subheader("Prediction Results")

            st.write("**Predicted crop:**", predicted_crop)
            st.write(
                "**Possible condition:**",
                disease.split("___")[-1].replace("_", " ")
            )

            st.metric("Model confidence", f"{confidence:.2f}%")

            # Crop mismatch warning
            if selected_crop != "Not sure" and selected_crop != predicted_crop:
                st.error(
                    f"Crop mismatch! You selected {selected_crop}, "
                    f"but the model predicted {predicted_crop}. "
                    "Please check your image."
                )
            elif selected_crop != "Not sure":
                st.success("Selected crop matches the model prediction.")

            # Confidence warning
            if confidence >= 80:
                st.success("High model confidence. Verify the result.")
            elif confidence >= 60:
                st.warning("Moderate confidence. The result may be incorrect.")
            else:
                st.error("Low confidence! Upload a clearer leaf image.")

            info = DISEASE_INFO.get(
                disease,
                {
                    "description": "No additional information available.",
                    "advice": "Consult a local agricultural expert."
                }
            )

            st.subheader("About this condition")
            st.write(info["description"])

            st.subheader("Suggested next steps")
            st.write(info["advice"])

            st.warning(
                "Educational AI prototype only. This is not a "
                "definitive plant diagnosis. Model confidence does "
                "not guarantee correctness. Consult an agricultural "
                "expert before taking treatment decisions."
            )

    except Exception as e:
        st.error(f"Unable to process image: {e}")

st.divider()

st.subheader("About the Model")
st.write("Model: ResNet18")
st.write("Supported classes: 23")
st.write("Test dataset accuracy: **94.71%**")

st.caption(
    "Dataset accuracy may differ from real-world field performance."
)

st.divider()
st.caption("FarmGuardAI | AI & Data Science Portfolio Project")
