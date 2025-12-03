# Revenue & Budget Analysis

# Highest-grossing movies

# Most profitable movies (Revenue − Budget)

# Average revenue by genre  compare_rating_revenue, rating_revenue_correlation,rating_votes,
import pandas as pd
from analysis import plot_revenue_trend,revenue_trend_over_years
df=pd.read_csv("movie.csv")

def highest_grossing(df):
    top_movie=df.sort_values(by='Revenue', ascending=False).head()
    return top_movie
def profitable(df):
    df['profit']=df['Revenue']-df['Budget']
    profit_movie=df.sort_values(by='profit', ascending=False).head()
    return profit_movie
def avg_revenue_genre(df):
    movies=df.groupby('Genre')['Revenue'].mean().sort_values(ascending=False)
    return movies

def Top_rated(df):
    top_rated=df.sort_values(by='Rating',ascending=False).head(5)[['Title']]
    return top_rated

def rating_vs_revenue(df):
    return df[['Title', 'Rating', 'Revenue']]

def genre_analyis(df):
    genre=df.groupby('Genre').size()
    return genre
def avg_genre(df):
    avg_rating=df.groupby('Genre')['Rating'].mean().sort_values(ascending=False)
    return avg_rating
def Movies_per_year(df):
    df['ReleaseDate']=pd.to_datetime(df['ReleaseDate'], errors='coerce')
    df['Year'] = df['ReleaseDate'].dt.year
    release_movie= df.groupby('Year')['Title'].count().sort_index()
    return release_movie




def main():
    # result=highest_grossing(df)
    # print(result)
    
    # result1=highest_grossing(df)
    # print(result1)

    # result2=avg_revenue_genre(df)
    # print(result2)

    # result3=Top_rated(df)
    # print(result3)

    # r1= rating_vs_revenue(df)
    # print(r1)
    # compare_rating_revenue(df)
    # rating_votes(df)

    # # Print correlation result
    # corr = rating_revenue_correlation(df)
    # print("Correlation between Rating and Revenue:", corr)

    genre=genre_analyis(df)
    print("genre_analyis",genre)

    a=avg_genre(df)
    print(a)
    b=Movies_per_year(df)
    print(b)
    revenue_per_year = revenue_trend_over_years(df)
    print("Revenue per year:")
    print(revenue_per_year)

    # Plot revenue trend
    plot_revenue_trend(df)

if __name__ == "__main__":
    
    main()