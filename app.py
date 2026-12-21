import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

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

st.sidebar.header("Filters")

age_min = int(df["Age (yrs)"].min())
age_max = int(df["Age (yrs)"].max())
age_range = st.sidebar.slider("Age (years)", age_min, age_max, (age_min, age_max))

group = st.sidebar.selectbox("Group", ["All patients", "No PCOS", "PCOS"])

filtered = df[(df["Age (yrs)"] >= age_range[0]) & (df["Age (yrs)"] <= age_range[1])]
if group == "No PCOS":
    filtered = filtered[filtered["PCOS (Y/N)"] == 0]
elif group == "PCOS":
    filtered = filtered[filtered["PCOS (Y/N)"] == 1]

st.subheader("Results")
st.write(f"{len(filtered)} of {len(df)} patients match your filters")
if len(filtered) == 0:
    st.warning("No patients match these filters. Try widening them.")
else:
    col1, col2, col3 = st.columns(3)
    col1.metric("Average BMI", f"{filtered['BMI'].mean():.1f}")
    col2.metric("Average AMH (ng/mL)", f"{filtered['AMH(ng/mL)'].mean():.1f}")
    col3.metric("Share with PCOS", f"{filtered['PCOS (Y/N)'].mean() * 100:.0f}%")

    fig, ax = plt.subplots()
    ax.hist(filtered["BMI"], bins=15, color="#2a6f97")
    ax.set_title("BMI of matching patients")
    ax.set_xlabel("BMI")
    ax.set_ylabel("Number of patients")
    st.pyplot(fig)
st.dataframe(filtered.head(20))
