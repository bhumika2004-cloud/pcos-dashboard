import streamlit as st
import pandas as pd
import numpy as np

st.title("PCOS Risk Factor Explorer")
st.write("An interactive look at a public Kaggle dataset of 541 patients.")

@st.cache_data
def load_data():
    df = pd.read_csv("pcos_clean.csv")
    df.loc[df["Patient File No."] == 330, ["FSH(mIU/mL)", "FSH/LH"]] = np.nan
    df.loc[df["Patient File No."] == 456, ["LH(mIU/mL)", "FSH/LH"]] = np.nan
    df.loc[df["Vit D3 (ng/mL)"] > 1000, "Vit D3 (ng/mL)"] = np.nan
    return df

df = load_data()

st.subheader("The data")
st.write(f"{len(df)} patients and {df.shape[1]} columns")
st.dataframe(df.head(20))
