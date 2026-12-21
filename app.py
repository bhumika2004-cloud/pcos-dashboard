import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="PCOS Risk Factor Explorer", page_icon="📊", layout="wide")

GREY, BLUE = "#9aa5b1", "#2a6f97"
NAMES = {0: "No PCOS", 1: "PCOS"}
COLORS = {0: GREY, 1: BLUE}

st.markdown(
    """
    <style>
    div[data-testid="stMetric"] {
        background: rgba(42, 111, 151, 0.08);
        padding: 14px 16px;
        border-radius: 12px;
        border-left: 5px solid #2a6f97;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_data():
    df = pd.read_csv("pcos_clean.csv")
    df.loc[df["Patient File No."] == 330, ["FSH(mIU/mL)", "FSH/LH"]] = np.nan
    df.loc[df["Patient File No."] == 456, ["LH(mIU/mL)", "FSH/LH"]] = np.nan
    df.loc[df["Vit D3 (ng/mL)"] > 1000, "Vit D3 (ng/mL)"] = np.nan
    return df


def tidy(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


df = load_data()

# ---------- Header ----------
st.title("📊 PCOS Risk Factor Explorer")
st.caption(
    "An interactive look at a public Kaggle dataset of 541 patients from hospitals in Kerala, India. "
    "Use the filters on the left, then explore the tabs below."
)

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
age_min, age_max = int(df["Age (yrs)"].min()), int(df["Age (yrs)"].max())
age_range = st.sidebar.slider("Age (years)", age_min, age_max, (age_min, age_max))
bmi_min, bmi_max = int(df["BMI"].min()), int(df["BMI"].max()) + 1
bmi_range = st.sidebar.slider("BMI", bmi_min, bmi_max, (bmi_min, bmi_max))
group = st.sidebar.selectbox("Group (for the numbers and table)", ["All patients", "No PCOS", "PCOS"])
st.sidebar.caption("The charts always compare both groups for the selected age and BMI range.")

base = df[
    (df["Age (yrs)"] >= age_range[0]) & (df["Age (yrs)"] <= age_range[1])
    & (df["BMI"] >= bmi_range[0]) & (df["BMI"] <= bmi_range[1])
]
filtered = base
if group == "No PCOS":
    filtered = base[base["PCOS (Y/N)"] == 0]
elif group == "PCOS":
    filtered = base[base["PCOS (Y/N)"] == 1]

# ---------- Summary numbers ----------
if len(filtered) == 0:
    st.warning("No patients match these filters. Try widening them.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Patients matching", f"{len(filtered)} of {len(df)}")
c2.metric("Average BMI", f"{filtered['BMI'].mean():.1f}")
c3.metric("Average AMH (ng/mL)", f"{filtered['AMH(ng/mL)'].mean():.1f}")
c4.metric("Share with PCOS", f"{filtered['PCOS (Y/N)'].mean() * 100:.0f}%")

both_groups = base["PCOS (Y/N)"].nunique() == 2

# ---------- Tabs ----------
tab1, tab2, tab3, tab4 = st.tabs(["BMI", "Symptoms", "Hormones", "Data"])

with tab1:
    st.subheader("BMI distribution by group")
    if not both_groups:
        st.info("Widen the filters to compare both groups.")
    else:
        bins = np.linspace(base["BMI"].min(), base["BMI"].max(), 16)
        fig, ax = plt.subplots(figsize=(8, 4))
        for g in (0, 1):
            ax.hist(base.loc[base["PCOS (Y/N)"] == g, "BMI"], bins=bins, alpha=0.65,
                    density=True, color=COLORS[g], label=NAMES[g])
        ax.set_xlabel("BMI")
        ax.set_ylabel("Share of patients")
        ax.legend(frameon=False)
        tidy(ax)
        st.pyplot(fig)
        st.caption("The groups overlap a lot, so BMI alone cannot tell them apart. "
                   "The PCOS group sits slightly higher on average.")

with tab2:
    st.subheader("How common is each symptom?")
    if not both_groups:
        st.info("Widen the filters to compare both groups.")
    else:
        cols = ["Weight gain(Y/N)", "hair growth(Y/N)", "Skin darkening (Y/N)", "Hair loss(Y/N)", "Pimples(Y/N)"]
        rates = base.groupby("PCOS (Y/N)")[cols].mean() * 100
        rates = rates.rename(index=NAMES)
        rates.columns = [c.replace("(Y/N)", "").strip().capitalize() for c in rates.columns]
        fig2, ax2 = plt.subplots(figsize=(8, 4))
        rates.T.plot(kind="bar", ax=ax2, color=[GREY, BLUE], width=0.75)
        ax2.set_ylabel("% of patients")
        ax2.set_xlabel("")
        ax2.legend(frameon=False, title="")
        plt.xticks(rotation=25, ha="right")
        tidy(ax2)
        plt.tight_layout()
        st.pyplot(fig2)
        st.caption("Many patients without PCOS also report symptoms, so no single symptom can diagnose PCOS.")

with tab3:
    st.subheader("AMH by group")
    if not both_groups:
        st.info("Widen the filters to compare both groups.")
    else:
        data = [base.loc[base["PCOS (Y/N)"] == g, "AMH(ng/mL)"].dropna() for g in (0, 1)]
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        bp = ax3.boxplot(data, patch_artist=True)
        for patch, g in zip(bp["boxes"], (0, 1)):
            patch.set_facecolor(COLORS[g])
            patch.set_alpha(0.7)
        ax3.set_xticklabels([NAMES[0], NAMES[1]])
        ax3.set_ylabel("AMH (ng/mL)")
        tidy(ax3)
        st.pyplot(fig3)
        st.caption("Median AMH is higher in the PCOS group, but the boxes overlap.")

        st.subheader("Median hormone levels")
        hormones = ["FSH(mIU/mL)", "LH(mIU/mL)", "AMH(ng/mL)", "TSH (mIU/L)", "PRL(ng/mL)", "Vit D3 (ng/mL)"]
        med = base.groupby("PCOS (Y/N)")[hormones].median().round(2).rename(index=NAMES)
        st.dataframe(med)
        st.caption("Medians are used because a few extreme values can distort averages.")

with tab4:
    st.subheader("Matching patients")
    show = ["Patient File No.", "PCOS (Y/N)", "Age (yrs)", "BMI", "Weight (Kg)", "AMH(ng/mL)",
            "FSH(mIU/mL)", "LH(mIU/mL)", "Weight gain(Y/N)", "hair growth(Y/N)",
            "Skin darkening (Y/N)", "Hair loss(Y/N)", "Pimples(Y/N)"]
    st.dataframe(filtered[show], hide_index=True)
    st.download_button("Download these rows as CSV", filtered[show].to_csv(index=False),
                       file_name="pcos_filtered.csv", mime="text/csv")

# ---------- Footer ----------
with st.expander("About this data and its limits"):
    st.write(
        "- Source: Kaggle, *Polycystic ovary syndrome (PCOS)* by Prasoon Kottarathil.\n"
        "- Three clearly impossible entries were set to missing (an FSH of 5052, an LH of 2018, "
        "and vitamin D3 values above 1000).\n"
        "- The data comes from hospitals in one region of India, so it may not match other populations.\n"
        "- The dashboard shows associations, not causes. It is a learning project and is not medical advice."
    )
