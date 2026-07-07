import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# load dataset
df = pd.read_csv('data/netflix_titles.csv')

print(df.head())

# checks the total no of rows and columns
print(f"columns are {df.shape[0]} and rows are {df.shape[1]}")

# check missing values
print(df.isna())
print(df.isnull().sum())

# movies and tv shows
movie_count  = (df['type'] == 'Movie').sum()
print("total no of movies in the data is : ", movie_count)

tv_show_count = (df['type'] == 'TV Show').sum()
print("total no of tv shows in the data is : ", tv_show_count)

missing_director = df['director'].isnull().sum()
print("movies and tv shows which does not have any director in the data are : ", missing_director)

missing_country = df['country'].isnull().sum()
print("movies and tv shows with unknown countries are : ", missing_country)

released_bteween_2018_2019 = ((df['release_year']>2017)&(df['release_year']<2020)).sum()
print("movies and tv shows that released between 2017 and 2020 are : ", released_bteween_2018_2019)

print(df['rating'].value_counts())
print("total titles available on netflix : ",df['title'].value_counts().sum())

total_movies_tvshows = df['title'].value_counts().sum()
print("percentage of movies present : ", (movie_count/total_movies_tvshows)*100)
print("percentage of tv shows  present : ", (tv_show_count/total_movies_tvshows)*100)

type_counts = df["type"].value_counts()
print(type_counts)
plt.figure(figsize=(4,4))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.savefig("images/movies_vs_tvshows.png", dpi=300, bbox_inches="tight")

# country analyses
top_countries = df['country'].value_counts().head(10)
print("Top 10 countries that produced the most netflix content \n", top_countries)
plt.figure(figsize=(10,6))
sns.barplot(x=top_countries.values, y=top_countries.index, palette="viridis")
plt.ylabel("country")
plt.xlabel("no of titles")
plt.title("Top 10 countries")
plt.savefig("images/top_countries.png", dpi=300, bbox_inches="tight")

# content growth
content = df['release_year'].value_counts().sort_index().head(50)
plt.figure(figsize=(5,5))
plt.plot(content.index, content.values, data=df)
plt.xlabel("release year")
plt.ylabel("number of titles")
plt.savefig("images/content_growth.png", dpi=300, bbox_inches="tight")

# rating distribution
rating_counts = df["rating"].value_counts()
plt.figure(figsize=(10,6))
sns.countplot(y="rating",order=rating_counts.index, data=df, palette='coolwarm')
plt.title("Netflix Rating Distribution")
plt.xlabel("Count")
plt.ylabel("Rating")
plt.savefig("images/rating_distribution.png", dpi=300, bbox_inches="tight")

tvma = (df['rating'] == "TV-MA").sum()
print("Total no of Movies and tv shows for the mature audience (18+) are : ", tvma)

tv14 = (df['rating'] == "TV-14").sum()
print("Total no of movies and tv shows that should be for the children having age below 14 are : ", tv14)

# genre analysis
genre = df['listed_in'].value_counts().head(10).sort_values()
print("The most common genre on the netflix is drama and no of movies and tv shows for this genre are : ",genre)
plt.figure(figsize=(10,6))
plt.plot(genre.values, genre.index, data=df)
plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.savefig("images/top_genres", dpi=300, bbox_inches="tight")

genre_year = df.copy()
genre_year["listed_in"] = (genre_year["listed_in"].str.split(", "))
genre_year = genre_year.explode("listed_in")
genre_trend = (genre_year.groupby(["release_year","listed_in"]).size().reset_index(name="Count"))
top5 = (genre_year["listed_in"].value_counts().head(5).index)
genre_trend = genre_trend[genre_trend["listed_in"].isin(top5)]
plt.figure(figsize=(14,7))
sns.lineplot(data=genre_trend,x="release_year",y="Count",hue="listed_in")
plt.title("Top Genre Trends Over Time")
plt.savefig("images/genre_trend.png", dpi=300, bbox_inches="tight")

plt.show()
