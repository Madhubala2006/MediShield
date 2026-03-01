import streamlit as st
import pytesseract
from PIL import Image
import pandas as pd
from interaction_engine import check_interactions
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
st.set_page_config(page_title="MediShield", layout="wide")
st.title(" MediShield")
st.subheader("Pharmacy-Level Prescription Safety Validator")
st.markdown("---")
drug_data = pd.read_csv("drug_data.csv")
known_drugs = drug_data["drug_name"].tolist()
st.header("Old Prescription")
col1, col2 = st.columns(2)
with col1:
    old_image = st.file_uploader("Upload Old Prescription Image", type=["png", "jpg", "jpeg"], key="old_img")
with col2:
    old_text_manual = st.text_area("Or Paste Old Prescription Text", key="old_text")

old_text = ""

if old_image is not None:
    image = Image.open(old_image)
    st.image(image, caption="Old Prescription", use_column_width=True)
    old_text = pytesseract.image_to_string(image)
elif old_text_manual:
    old_text = old_text_manual
st.markdown("---")
st.header("New Prescription")

col3, col4 = st.columns(2)

with col3:
    new_image = st.file_uploader("Upload New Prescription Image", type=["png", "jpg", "jpeg"], key="new_img")

with col4:
    new_text_manual = st.text_area("Or Paste New Prescription Text", key="new_text")

new_text = ""

if new_image is not None:
    image2 = Image.open(new_image)
    st.image(image2, caption="New Prescription", use_column_width=True)
    new_text = pytesseract.image_to_string(image2)
elif new_text_manual:
    new_text = new_text_manual
st.markdown("---")

if st.button(" Analyze Combined Prescriptions"):

    if not old_text and not new_text:
        st.warning("Please upload or paste at least one prescription.")
    else:
        old_drugs = []
        for drug in known_drugs:
            if drug.lower() in old_text.lower():
                old_drugs.append(drug)
        new_drugs = []
        for drug in known_drugs:
            if drug.lower() in new_text.lower():
                new_drugs.append(drug)

        combined_drugs = list(set(old_drugs + new_drugs))

        st.subheader("Detected Medicines")

        colA, colB = st.columns(2)

        with colA:
            st.write("**Old Prescription Medicines:**")
            if old_drugs:
                for d in old_drugs:
                    st.write("•", d)
            else:
                st.write("None detected")
        with colB:
            st.write("**New Prescription Medicines:**")
            if new_drugs:
                for d in new_drugs:
                    st.write("•", d)
            else:
                st.write("None detected")
        st.markdown("---")
        duplicates = set(old_drugs).intersection(set(new_drugs))
        if duplicates:
            st.warning("⚠️ Duplicate Medicines Detected:")
            for d in duplicates:
                st.write("•", d)
        if combined_drugs:
            results = check_interactions(combined_drugs)
            if not results:
                st.success("🟢 No major risks detected.")
            else:
                st.error("🚨 Potential Interaction Risks Found:")
                for warning in results:
                    st.write("•", warning)
