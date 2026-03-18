def get_top_genres(df):
    df['listed_in'] = df['listed_in'].str.split(',')
    df_genre = df.explode('listed_in')

    top_genres = df_genre['listed_in'].value_counts().head(10)
    return top_genres


def get_top_countries(df):
    df['country'] = df['country'].str.split(',')
    df_country = df.explode('country')

    top_countries = df_country['country'].value_counts().head(10)
    return top_countries