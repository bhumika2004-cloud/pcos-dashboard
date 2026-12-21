# PCOS Risk Factor Explorer

An interactive dashboard for exploring a public Kaggle dataset of 541 patients from hospitals in Kerala, India, built with Python, pandas, Matplotlib, and Streamlit.

**Live app:** https://pcos-explorer.streamlit.app

**Full analysis:** [PCOS_Risk_Factor_Analysis](https://github.com/bhumika2004-cloud/PCOS_Risk_Factor_Analysis) (cleaning, SQL, and charts)

## What you can do

- Filter patients by **age range** and by **group** (all patients, PCOS, or no PCOS) using the sidebar.
- See summary numbers update for the matching patients: average BMI, average AMH, and the share with PCOS.
- View a BMI histogram for the matching patients.
- Compare how common five symptoms are in each group across the selected age range.
- Browse the first rows of the matching patient table.

## How it works

- `app.py` loads `pcos_clean.csv` with pandas and builds the page with Streamlit.
- The dashboard reapplies the data fixes from my analysis, setting three clearly impossible entries to missing (an FSH of 5052, an LH of 2018, and vitamin D3 values above 1000), so its numbers match my notebook.
- I checked the dashboard against my notebook results (for example, average BMI of 23.7 without PCOS and 25.5 with PCOS).

## Run it locally

```
git clone https://github.com/bhumika2004-cloud/pcos-dashboard.git
cd pcos-dashboard
pip install -r requirements.txt
streamlit run app.py
```

## Data source

Kaggle, "Polycystic ovary syndrome (PCOS)" by Prasoon Kottarathil. `pcos_clean.csv` is my cleaned version of that data.

## Limitations

- The data comes from hospitals in one region of India, so it may not match other populations.
- Hospital patients are not a random sample, so the share of patients with PCOS here does not show how common PCOS is.
- The dashboard shows **associations, not causes**, and no single measurement or symptom can diagnose PCOS.
- This is a learning project and is not medical advice.

## Tools

Python, pandas, NumPy, Matplotlib, Streamlit, Streamlit Community Cloud, GitHub

## Contact

Bhumika Khadka | [LinkedIn](https://www.linkedin.com/in/bhumika-khadka) | [Portfolio](https://bhumika2004-cloud.github.io/Bhumika-portfolio/)
