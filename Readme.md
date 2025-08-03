Invoice Insight Tool

A lightweight OCR-based Python tool to extract key fields from Amazon invoice images such as:

- Order Number  
- Order Date  
- Invoice Number  
- Total Amount  

Built using:
- Python
- Streamlit (for UI)
- Tesseract OCR
- Regex (for pattern matching)

Features

- Upload invoice images (`.jpg`, `.png`)
- Extract structured data instantly
- Export results to CSV
- Web-based UI with Streamlit


Folder Structure

Invoice_Insight_tool/

 app.py # Streamlit app GUI
 extract.py # OCR + Regex logic
 requirements.txt # Required libraries
 sample_invoices/ # Store test images
 output/ # Generated CSVs

Setup Instructions

1. Install Dependencies

    pip install -r requirements.txt

2. Install Tesseract OCR Engine
   Windows:
   Download and install from: https://github.com/tesseract-ocr/tesseract

   Add the install path (e.g., C:\Program Files\Tesseract-OCR) to your system's PATH.

3. Run the App
   "streamlit run app.py"



