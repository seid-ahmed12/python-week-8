# CORD-19 Data Explorer

A data exploration project analyzing COVID-19 research papers using the CORD-19 metadata dataset. This project demonstrates **data loading, cleaning, analysis, visualization, and interactive exploration using Streamlit**.

---

## **Project Overview**

The goal of this project is to:

- Load and clean the CORD-19 metadata dataset.
- Explore trends in publications over time.
- Identify top journals and sources publishing COVID-19 research.
- Perform basic text analysis on paper titles.
- Build an interactive **Streamlit app** for data visualization.

---

## **Folder Structure**

CORD19-Data-Explorer/
│── data/
│ └── metadata.csv
│
│── notebooks/
│ └── cord19_analysis.ipynb
│
│── app/
│ └── app.py
│
│
│── scripts/
│ └── data_cleaning.py
│
│── requirements.txt
│── README.md



---

## **Setup Instructions**

1. Clone the repository:

```bash
git clone <https://github.com/seid-ahmed12/python-week-8>
cd CORD19-Data-Explorer
Install dependencies:


pip install -r requirements.txt
Launch the Streamlit app:


streamlit run app/app.py
Open your browser at the URL shown in the terminal 

Data Loading & Cleaning
Dataset: metadata.csv from the CORD-19 dataset

Key steps:

Load data into a Pandas DataFrame.

Handle missing values (drop or fill).

Convert publish_time to datetime.

Extract year and compute abstract_word_count.

Analysis & Visualizations
Publications by year (bar chart).

Top journals publishing COVID-19 papers (bar chart).

Word cloud of most frequent words in titles.

Distribution of papers by source.

Additional insights:

Rapid growth in publications in 2020–2021.

Common terms in titles: "infection", "virus", "pandemic".

Streamlit App Features
Interactive year range slider to filter papers.

Display filtered data table.

Show bar charts of publications and top journals.

Generate word cloud dynamically from filtered titles.

Dependencies
pandas

numpy

matplotlib

seaborn

streamlit

wordcloud

See requirements.txt for exact versions.

Author & Reflection
Developed by Seid Ahmed.

Challenges faced:

Handling missing dates and abstracts.

Text cleaning for word cloud generation.

Learning outcomes:

Data cleaning, exploration, and visualization.

Building interactive dashboards with Streamlit.