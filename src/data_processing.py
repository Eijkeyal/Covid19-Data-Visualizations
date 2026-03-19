import pandas as pd


# ---------------------------------------------------------
# 1. Load raw datasets
def load_raw_datasets():

    # confirmed (works normally)
    confirmed = pd.read_csv("../Data/raw_data/time_series_covid19_confirmed_global.csv")

    # deaths (fix header problem)
    deaths = pd.read_csv("../Data/raw_data/time_series_covid19_deaths.csv")
    if "Unnamed: 0" in deaths.columns:
        deaths.columns = deaths.iloc[0]
        deaths = deaths[1:]

    # recovered (same header problem fix)
    recovered = pd.read_csv("../Data/raw_data/time_series_covid19_recovered_global.csv")
    if "Unnamed: 0" in recovered.columns:
        recovered.columns = recovered.iloc[0]
        recovered = recovered[1:]

    return confirmed, deaths, recovered


# ---------------------------------------------------------
# 2. Reshape data (wide → long)
# ---------------------------------------------------------
def reshape_to_long(df, value_name):

    # Fix column name variations
    df = df.rename(columns={
        "Province_State": "Province/State",
        "Country_Region": "Country/Region",
        "Long_": "Long",
        "Longitude": "Long",
        "Latitude": "Lat"
    })

    # Remove extra spaces if any
    df.columns = df.columns.str.strip()

    # If Province/State column is missing, create it
    if "Province/State" not in df.columns:
        df["Province/State"] = None

    df_long = df.melt(
        id_vars=["Province/State", "Country/Region", "Lat", "Long"],
        var_name="Date",
        value_name=value_name
    )

    return df_long
# ---------------------------------------------------------
# 3. Add continent column
# ---------------------------------------------------------

def add_continent(df):

    continent_map = {
        'Nepal': 'Asia',
        'India': 'Asia',
        'China': 'Asia',
        'Japan': 'Asia',
        'South Korea': 'Asia',

        'USA': 'North America',
        'Canada': 'North America',
        'Mexico': 'North America',

        'Brazil': 'South America',
        'Argentina': 'South America',
        'Chile': 'South America',

        'UK': 'Europe',
        'France': 'Europe',
        'Germany': 'Europe',
        'Italy': 'Europe',
        'Spain': 'Europe',

        'South Africa': 'Africa',
        'Egypt': 'Africa',
        'Nigeria': 'Africa',

        'Australia': 'Oceania',
        'New Zealand': 'Oceania'
    }

    df['Continent'] = df['Country/Region'].map(continent_map)

    return df