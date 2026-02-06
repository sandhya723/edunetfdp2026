import streamlit as st
import pandas as pd
st.set_page_config(page_title="Demo",page_icon="https://copilot.microsoft.com/th/id/BCO.3f64a709-ceb4-4743-9b4f-0f7169b691a9.png")
st.title("Student's Placement Data")
data = st.file_uploader("Upload Student's Data")
if data is not None:
    st.success("File Uploaded")
    df = pd.read_csv(data)
    st.dataframe(df)
