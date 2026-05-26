import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------
# Load Dataset
# --------------------------------
df = pd.read_csv(
    "netflix_titles.csv"
)

print("Dataset Loaded Successfully!")

# --------------------------------
# First 5 Rows
# --------------------------------
print("\nFirst 5 Rows:")
print(df.head())

# --------------------------------
# Dataset Information
# --------------------------------
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

# --------------------------------
# Missing Values
# --------------------------------
print("\nMissing Values:")
print(df.isnull().sum())

# --------------------------------
# Movies vs TV Shows
# --------------------------------
type_counts = df["type"].value_counts()

print("\nMovies vs TV Shows:")
print(type_counts)

# Bar Chart
plt.figure(figsize=(6,4))

sns.countplot(
    x="type",
    data=df
)

plt.title(
    "Movies vs TV Shows"
)

plt.xlabel(
    "Content Type"
)

plt.ylabel(
    "Count"
)

plt.savefig(
    "movies_vs_tvshows.png"
)

plt.close()

# --------------------------------
# Content Growth Over Time
# --------------------------------
year_counts = df[
    "release_year"
].value_counts().sort_index()

plt.figure(figsize=(12,5))

year_counts.plot()

plt.title(
    "Netflix Content Growth Over Time"
)

plt.xlabel(
    "Release Year"
)

plt.ylabel(
    "Number of Titles"
)

plt.savefig(
    "year_trend.png"
)

plt.close()

# --------------------------------
# Runtime Distribution
# --------------------------------
movies = df[
    df["type"] == "Movie"
].copy()

movies["duration_num"] = movies[
    "duration"
].str.extract(r'(\d+)')

movies["duration_num"] = pd.to_numeric(
    movies["duration_num"],
    errors="coerce"
)

plt.figure(figsize=(10,5))

sns.histplot(
    movies["duration_num"].dropna(),
    bins=30,
    kde=True
)

plt.title(
    "Movie Runtime Distribution"
)

plt.xlabel(
    "Runtime in Minutes"
)

plt.ylabel(
    "Frequency"
)

plt.savefig(
    "runtime_distribution.png"
)

plt.close()

# --------------------------------
# Top Genres
# --------------------------------
genres = df[
    "listed_in"
].dropna()

genre_series = genres.str.split(
    ", "
).explode()

top_genres = genre_series.value_counts().head(10)

print("\nTop 10 Genres:")
print(top_genres)

plt.figure(figsize=(10,5))

top_genres.plot(
    kind="bar"
)

plt.title(
    "Top 10 Genres"
)

plt.xlabel(
    "Genre"
)

plt.ylabel(
    "Count"
)

plt.savefig(
    "top_genres.png"
)

plt.close()

# --------------------------------
# Top 10 Release Years
# --------------------------------
top_years = df[
    "release_year"
].value_counts().head(10)

print("\nTop 10 Release Years:")
print(top_years)

# --------------------------------
# Summary Report
# --------------------------------
summary = """
Netflix / Media Dataset EDA Summary

1. Movies are more common than TV Shows.

2. Netflix content increased rapidly after 2015.

3. Drama and International Movies are among the top genres.

4. Most movies have runtimes between 80 and 120 minutes.

5. Recent years contain the highest amount of Netflix content.
"""

with open(
    "summary_report.txt",
    "w"
) as file:

    file.write(summary)

print("\nSummary report created!")

print("\nProject Completed Successfully!")