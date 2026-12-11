import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ratings_df = pd.read_csv('ratings.csv')
print('Ratings Data:')
print(ratings_df.head(), "\n")
movies_df = pd.read_csv('movies.csv')

print("Movies Data:")

print(movies_df.head(), "\n")
movies_df['year'] = movies_df['title'].str.extract(r'\((\d{4})\)', expand=False)

movies_df['title'] = movies_df['title'].str.replace(r'\(\d{4}\)', '', regex=True).str.strip()

print("Cleaned Movies Data:")
print("movies_df.head()," "\n")

movies_df['genre'] = movies_df['genre'].str.split('|')

movies_copy = movies_df.copy()
for index, row in movies_df.interrows():
    for genre in row['genre'].str.split('|'):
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

user_input = [
    {'title' : 'Grand Slam', 'rating': 5.6},
    {'title' : 'Zero', 'rating': 7},
    {'title' : 'Jumanji', 'rating': 8.5},
    {'title' : 'Toy Story', 'rating': 4.5},
]

movies_input = pd.DataFrame(user_input)
movies_input

input_id = movies_df[movies_df['title'].isin(movies_input['title'].tolist())]
movies_input = pd.merge(input_id, movies_input)
movies_input = movies_input.drop(['genres', 'year'], axis=1)
movies_input

movies_user = movies_copy[movies_copy['movieId'].isin(movies_input['movieId'].tolist())]
movies_user = movies_user.reset_index(drop=True)

UserProfile = UserGenreTable.transpose().dot(movies_input['rating'])
UserProfile

plt.figure(figsize=(10, 5))
plt.bar(UserProfile.index, UserProfile.values, color='#FF6B6B')
plt.title('Your Taste Profile')
plt.xlabel('Genre')
plt.ylabel('Weight')
plt.xticks(rotation= 45, ha='right')
plt.tight_layout()
plt.show()

GenreTabel = movies_copy.set_index(movies_copy['movieId'])
GenreTabel = GenreTabel.drop(['movieId', 'title', 'genres', 'year'], axis=1)

Recommendation_df = ((GenreTabel * UserProfile).sum(axis=1)) / UserProfile.sum()
Recommendation_df = Recommendation_df.sort_values(ascending=False)
Recommendation_df.head()

RecommendationTable = movies_df.loc[movies_df['movieId'].isin(Recommendation_df.head(20).keys())]
RecommendationTable 

top10_scores = Recommendation_df.head(10)
top10_titles = movies_df.set_index('movieId').loc[top10_scores.index]['title']

plt.figure(figsize=(8, 6))
plt.barh(top10_titles[::-1], top10_scores.values[::-1], color='#51CF66')
plt.title('Top 10 Picks')
plt.xlabel('Match Score')
plt.tight_layout()
plt.show()