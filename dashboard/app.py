import os

import streamlit as st
import pandas as pd

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_PATH = os.path.join(ROOT_DIR, 'data', 'clustered_customers.csv')

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

st.title('Customer Segmentation Dashboard')

try:
    df = load_data()
    st.write('### Clustered customer sample')
    st.dataframe(df.head())
    st.write('### Cluster counts')
    st.bar_chart(df['Cluster'].value_counts().sort_index())
except FileNotFoundError:
    st.error(
        f'The file {DATA_PATH} was not found. Run the notebook or `run_analysis.py` first to generate it.'
    )
