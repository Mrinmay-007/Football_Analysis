import streamlit as st
import pandas as pd
from io import StringIO
import main

st.title("⚽ Football Match Analyzer")

uploaded_file = st.file_uploader("Choose a video file", type=["mp4"])

if uploaded_file is not None:
    if uploaded_file.type == "video/mp4":
        with st.spinner("Analyzing video... Please wait."):
            output_path = main.main(uploaded_file)
        st.success("Analysis Complete!")
        st.video(output_path)
    elif uploaded_file.type == "text/csv":
        data = StringIO(uploaded_file.getvalue().decode("utf-8"))
        df = pd.read_csv(data)
        st.dataframe(df)
    else:
        st.error("Unsupported file type. Please upload a .mp4 or .csv file")
        

