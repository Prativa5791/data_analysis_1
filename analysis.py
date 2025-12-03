import matplotlib.pyplot as plt
import pandas as pd

# def compare_rating_revenue(df):
#     plt.scatter(df['Rating'], df['Revenue'])
#     plt.xlabel("Rating")
#     plt.ylabel("Revenue")
#     plt.title("Rating vs Revenue")
#     plt.show()

# def rating_revenue_correlation(df):
#     return df['Rating'].corr(df['Revenue'])

# def rating_votes(df):
#     plt.scatter(df['Rating'], df['Votes'])
#     plt.xlabel("Rating")
#     plt.ylabel("Votes")
#     plt.title("Rating vs Votes")
#     plt.show()

def revenue_trend_over_years(df):
    if 'Year' not in df.columns:
        df['ReleaseDate'] = pd.to_datetime(df['ReleaseDate'], errors='coerce')
        df['Year'] = df['ReleaseDate'].dt.year
    return df.groupby('Year')['Revenue'].sum().sort_index()

def plot_revenue_trend(df):
    revenue_per_year = revenue_trend_over_years(df)
    revenue_per_year.plot(kind='line', marker='o', figsize=(12,6))
    plt.xlabel('Year')
    plt.ylabel('Revenue')
    plt.title('Revenue Trend Over Years')
    plt.grid(True)
    plt.show()