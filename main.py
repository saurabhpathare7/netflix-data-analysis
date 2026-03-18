import pandas as pd

from cleaning import clean_data
from analysis import get_top_genres, get_top_countries
from visualization import plot_movies_vs_tv, plot_top_genres, plot_top_countries

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Clean data
df = clean_data(df)

# Analysis
top_genres = get_top_genres(df)
top_countries = get_top_countries(df)

# Print results
print("\nTop Genres:\n", top_genres)
print("\nTop Countries:\n", top_countries)

# Visualizations
plot_movies_vs_tv(df)
plot_top_genres(top_genres)
plot_top_countries(top_countries)

# Save cleaned data
df.to_csv("cleaned_netflix.csv", index=False)