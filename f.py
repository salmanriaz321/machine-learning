import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ratings_df = pd.read_csv('ratings.csv')
print('Ratings Data:')
print(ratings_df.head(), "\n")

movies_df['year'] = movies_df['title'].str.extract(r'\((\d{4}))\)', expand = False)
movies_df['title'] = movies_df['title'].str.replace(r'\((\d{4}))\)', '', regex=True).str.strip()

print("Cleaned Movies Data:")
print("movies_df.head()," "\n")

movies_df['genre'] = movies_df['genre'].str.split('|')

movies_copy = movies_df.copy()
for index, row in movies_df.interrows():
    for genre in row['genre'].str.split('|')
        movies_copy.at[index, genre] = 1

genre_cols = movies_copy.drop(['movieId', 'title', 'genre', 'year'], axis = 1)
movies_copy[genre_cols] = movies_copy[genre_cols].fillna(0)

print("One-Hot Encoded Movies:")
print(movies_copy.head(), "\n")

genre_columns = movies_copy.drop(['movieId', 'title', 'genre', 'year'], axis = 1)
genre_counts = genre_columns.sum().sort_values(assending=False)

plt.figure(figsize=(10,5))
plt.bar(genre_counts.index, genere_counts.values, color="#9C8307")
plt.title('Movies Per Genre')
plt.xlabel('Genre')
plt.ylabel('Number Of Movies')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
