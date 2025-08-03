import streamlit as st
import pytesseract
import cv2
import numpy as np
import pandas as pd
from PIL import Image
from Extract import extract_invoice_fields

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Streamlit GUI
st.set_page_config(page_title="Invoice Insight Tool", layout="centered")
st.title("🧾 Invoice Insight Tool")

uploaded_files = st.file_uploader("Upload invoice images", type=['png', 'jpg', 'jpeg'], accept_multiple_files=True)

if st.button("📤 Extract Info") and uploaded_files:
    results = []
    for file in uploaded_files:
        image = Image.open(file).convert("RGB")
        img = np.array(image)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
        fields = extract_invoice_fields(text)
        fields["File Name"] = file.name
        results.append(fields)

    df = pd.DataFrame(results)
    st.success("✅ Extraction Complete")
    st.dataframe(df)

    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download CSV", data=csv, file_name="invoice_summary.csv", mime="text/csv")

def reset_values():
       st.session_state.reset = True
       uploaded_files = None

st.button("Reset", on_click=reset_values)