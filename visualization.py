import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("darkgrid")


def plot_movies_vs_tv(df):
    sns.countplot(data=df, x='type')
    plt.title("Movies vs TV Shows")
    plt.show()


def plot_top_genres(top_genres):
    sns.barplot(x=top_genres.values, y=top_genres.index)
    plt.title("Top Genres")
    plt.show()


def plot_top_countries(top_countries):
    top_countries.plot(kind='barh')
    plt.title("Top Countries")
    plt.show()