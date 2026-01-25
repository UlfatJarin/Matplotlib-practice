import pandas as pd
import matplotlib.pyplot as plt

#load the data 
df = pd.read_csv("netflix_titles.csv")

#clean data
df = df.dropna(subset=['type'])

# count how many movies and tv show 
counts = df['type'].value_counts()

plt.bar(counts.index , counts.values, color='red' )
plt.xlabel('type ')
plt.ylabel('Count')
plt.title('Count Movies and TV shows')
plt.tight_layout()
# plt.show()

#Content Released Per year

content = df['release_year'].value_counts().sort_index()

plt.plot(content.index ,content.values , color='blue',linestyle ='-', linewidth=2, marker='o' )
plt.xlabel('year ')
plt.ylabel('number of title')
plt.title('Content Released Per year')
plt.tight_layout()
# plt.show()

#Top 10 Countries Producing Netflix Content

# country = df['country'].value_counts().head(10)

# # plt.figure(figsize=(8,6))

# plt.barh(country.index , country.values , color='green')
# plt.xlabel('number of movies')
# plt.ylabel('country ')
# plt.title('Countries Producing Netflix Content')
# plt.tight_layout()
# # plt.show()

# #Movie Duration Distribution

movies = df[df['type'] == 'Movie']
movies['duration'] = movies['duration'].str.replace('min','').astype(float)

plt.figure(figsize=(6,8))

plt.hist(movies['duration']  , bins=30 , color='pink', edgecolor= 'purple')
plt.xlabel('no of movies')
plt.ylabel('duration(min) ')
plt.title('Movie Duration Distribution')
plt.tight_layout()
plt.show()

#Rating Distribution

rating = df['rating'].value_counts()

plt.bar(rating.index , rating.values )
plt.xlabel('rating')
plt.ylabel('count ')
plt.title('Rating Distribution')
plt.tight_layout()
plt.show()




