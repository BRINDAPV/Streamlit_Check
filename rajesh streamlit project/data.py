import streamlit as st
import pandas as pd

st.title("SD Document Data")

# Create data
data = {
    "SD Document": [6023036529, 6023036528, 6023036527, 6023036526, 6023036525, 6023036524, 6023036523],
    "Item (SD)": [10, 10, 10, 10, 10, 10, 10],
    "Schedule Line Number": [0, 0, 0, 0, 0, 0, 0],
    "Selection": ["", "", "", "", "", "", ""],
    "Description": ["MS-BSVI-E20", "MS-BSVI-E20", "HSD-BSVI", "MS-BSVI-E20", "HSD-BSVI", "MS-BSVI-E20", "HSD-BSVI"],
    "Sales Document Type": ["ZOCR"] * 7,
    "Document Date": ["04-01-2026"] * 7
}

# Create DataFrame
df = pd.DataFrame(data)

# Display table
st.dataframe(df)
