import pandas as pd
def get_top_countries(df, n=10):
    return(
        df.groupby('Country/Region')['Confirmed']
        .max()
        .sort_values(ascending = False)
        .head(n)
    )