# ============================================================
# CORD-19 Data Exploration, Analysis, and Streamlit App
# ============================================================

# --------------------------
# Part 1: Data Loading & Exploration
# --------------------------
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import streamlit as st

# Load metadata CSV
df = pd.read_csv('metadata.csv')

# Inspect the first rows
print(df.head())

# DataFrame dimensions
print("Rows, Columns:", df.shape)

# Data types of columns
print(df.dtypes)

# Check missing values
print(df.isnull().sum())

# Basic statistics for numerical columns
print(df.describe())

# --------------------------
# Part 2: Data Cleaning & Preparation
# --------------------------

# Handle missing data
# Example: drop columns with too many missing values
cols_to_drop = ['sha', 'pmcid', 'license']
df_cleaned = df.drop(columns=cols_to_drop)

# Fill missing journals with 'Unknown'
df_cleaned['journal'] = df_cleaned['journal'].fillna('Unknown')

# Convert publish_time to datetime
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')

# Extract publication year
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Create abstract word count column
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].fillna('').apply(lambda x: len(x.split()))

# Save cleaned data for faster Streamlit loading
df_cleaned.to_csv('metadata_cleaned.csv', index=False)

# --------------------------
# Part 3: Data Analysis & Visualization
# --------------------------

# Publications by year
year_counts = df_cleaned['year'].value_counts().sort_index()
plt.figure(figsize=(10,5))
plt.bar(year_counts.index, year_counts.values)
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.title('Publications by Year')
plt.show()

# Top journals
top_journals = df_cleaned['journal'].value_counts().head(10)
plt.figure(figsize=(12,6))
top_journals.plot(kind='bar')
plt.title('Top 10 Journals Publishing COVID-19 Research')
plt.ylabel('Number of Publications')
plt.show()

# Word cloud of titles
all_titles = ' '.join(df_cleaned['title'].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
plt.figure(figsize=(15,7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.show()

# Distribution by source
if 'source_x' in df_cleaned.columns:
    source_counts = df_cleaned['source_x'].value_counts()
    plt.figure(figsize=(10,5))
    source_counts.plot(kind='bar')
    plt.title('Paper Counts by Source')
    plt.show()

# --------------------------
# Part 4: Streamlit Application
# --------------------------

# To run: streamlit run app.py

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# Load cleaned data
df_streamlit = pd.read_csv('metadata_cleaned.csv')

# Interactive year slider
year_range = st.slider("Select publication year range", 2019, 2025, (2020, 2021))
filtered_df = df_streamlit[(df_streamlit['year'] >= year_range[0]) & (df_streamlit['year'] <= year_range[1])]

# Top journals in selected range
st.subheader("Top Journals")
top_journals_filtered = filtered_df['j]()_
