import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers metadata interactively.")

# Load data
@st.cache
def load_data():
    df = pd.read_csv('metadata.csv')
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna('').apply(lambda x: len(str(x).split()))
    df['journal'] = df['journal'].fillna('Unknown')
    return df

df = load_data()

# Sidebar filters
year_range = st.slider("Select publication year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show filtered data
st.write(f"Number of papers: {filtered_df.shape[0]}")
st.dataframe(filtered_df[['title','journal','publish_time','source_x']].head(10))

# Visualization: Publications by year
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color='skyblue')
ax.set_title('Publications by Year')
ax.set_xlabel('Year')
ax.set_ylabel('Number of Papers')
st.pyplot(fig)

# Visualization: Top journals
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2)
ax2.set_title('Top Journals')
ax2.set_xlabel('Number of Papers')
ax2.set_ylabel('Journal')
st.pyplot(fig2)

# Word Cloud for Titles
titles = filtered_df['title'].dropna().str.lower()
words = ' '.join(titles).split()
stopwords = set(['the','and','of','in','on','for','with','to','a','an','study','covid','sars','cov','19'])
words = [w for w in words if w not in stopwords and re.match(r'\w+', w)]
word_counts = Counter(words)
wordcloud = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_counts)
fig3, ax3 = plt.subplots(figsize=(10,5))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)
