country = df['country'].value_counts().head(10)

# # plt.figure(figsize=(8,6))

# plt.barh(country.index , country.values , color='green')
# plt.xlabel('number of movies')
# plt.ylabel('country ')
# plt.title('Countries Producing Netflix Content')
# plt.tight_layout()
# # plt.show()

# #Movie Duration Distribution