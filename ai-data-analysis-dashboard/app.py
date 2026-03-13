import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Data Dashboard", layout="wide")

st.title("📊 AI-Powered Data Analysis Dashboard")
st.write("Upload your data and let AI help you find patterns.")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Data Preview")
    st.dataframe(df.head())
    
    st.subheader("Visual Analysis")
    cols = df.columns.tolist()
    x_axis = st.selectbox("X Axis", cols)
    y_axis = st.selectbox("Y Axis", cols)
    
    fig = px.scatter(df, x=x_axis, y=y_axis)
    st.plotly_chart(fig)
    
    st.sidebar.info("Tip: Use the AI prompt to ask questions about the data.")
