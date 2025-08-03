
import re

# Extraction logic
def extract_invoice_fields(text):
    data = {}

    date_match = re.search(r"Order Date[:\s]*([\d\.]{8,})", text, re.I)
    if date_match:
        data['Order Date'] = date_match.group(1)

    Inv_no_match = re.search(r"Invoice Number[:\s]*([A-Z0-9\-]+)", text, re.I)
    if Inv_no_match:
        data['Invoice Number'] = Inv_no_match.group(1)

    amt_match = re.search(r"invoice value[:\s]*(\d{1,3}(?:,\d{2,3})*(?:\.\d{2}))", text, re.I)
    if amt_match:
        data['Total Amount'] = amt_match.group(1)
    else:
        data['Total Amount'] = "None"

    odr_match = re.search(r"Order Number[:\s]*([\d\-]{10,})", text, re.I)
    if odr_match:
        data["Order Number"] = odr_match.group(1)

    return data