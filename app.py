import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Smart Analytics Tool", layout="wide")

st.title("Smart Analytics Tool")

uploaded_file = st.file_uploader(
    "Upload a CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.header("Dataset Preview")

    st.write("Shape of Dataset:", df.shape)

    st.markdown(
        df.head().to_html(),
        unsafe_allow_html=True
    )

    st.divider()

    st.header("Missing Value Analysis")

    missing = df.isnull().sum()

    st.markdown(
        missing.to_frame("Missing Values").to_html(),
        unsafe_allow_html=True
    )

    st.divider()

    st.header("Statistical Summary")

    st.markdown(
        df.describe().to_html(),
        unsafe_allow_html=True
    )

    st.divider()

    numeric_cols = df.select_dtypes(
        include=["number"]
    ).columns

    if len(numeric_cols) >= 1:

        st.header("Dynamic Visualizations")

        selected_col = st.selectbox(
            "Select Numeric Column",
            numeric_cols
        )

        fig1 = px.histogram(
            df,
            x=selected_col,
            title=f"Distribution of {selected_col}"
        )
        st.plotly_chart(fig1)

        fig2 = px.box(
            df,
            y=selected_col,
            title=f"Box Plot of {selected_col}"
        )
        st.plotly_chart(fig2)

        fig3 = px.scatter(
            df,
            x=numeric_cols[0],
            y=numeric_cols[-1],
            title="Scatter Plot"
        )
        st.plotly_chart(fig3)

        st.success("Analysis Completed Successfully ✅")