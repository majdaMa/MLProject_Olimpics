import pandas as pd
import os
import requests
from io import StringIO


#url = "https://raw.githubusercontent.com/ismayc/olympic-moderndive-data/main/athlete_events_through_2026.csv"

olympics = pd.read_csv("https://raw.githubusercontent.com/ismayc/olympic-moderndive-data/main/athlete_events_through_2026.csv")

if os.path.exists("olympics.csv"):
    os.remove("olympics.csv")
olympics.to_csv("olympics.csv", index=False)

olympics_metadata = pd.read_csv("https://raw.githubusercontent.com/ismayc/olympic-moderndive-data/main/data/edition_metadata.csv")

if os.path.exists("olympics_metadata.csv"):
    os.remove("olympics_metadata.csv")
olympics_metadata.to_csv("olympics_metadata.csv", index=False)

olympics_medals = pd.read_csv("https://raw.githubusercontent.com/ismayc/olympic-moderndive-data/main/data/medal_table_summary.csv")

if os.path.exists("olympics_medals.csv"):
    os.remove("olympics_medals.csv")
olympics_medals.to_csv("olympics_medals.csv", index=False)

headers = {
    "User-Agent": "Our World In Data data fetch/1.0"
}

# PKB
gdp = pd.read_csv(
    "https://ourworldindata.org/grapher/gdp-worldbank.csv?v=1&csvType=full&useColumnShortNames=false",
    storage_options=headers
)

if os.path.exists("gdp.csv"):
    os.remove("gdp.csv")
gdp.to_csv("gdp.csv", index=False)

# PKB per capita
gdp_per_capita = pd.read_csv(
    "https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv?v=1&csvType=full&useColumnShortNames=false",
    storage_options=headers
)

if os.path.exists("gdp_per_capita.csv"):
    os.remove("gdp_per_capita.csv")
gdp_per_capita.to_csv("gdp_per_capita.csv", index=False)

# Populacja
population = pd.read_csv(
    "https://ourworldindata.org/grapher/population.csv?v=1&csvType=full&useColumnShortNames=false",
    storage_options=headers
)

if os.path.exists("population.csv"):
    os.remove("population.csv")
population.to_csv("population.csv", index=False)




# Wydatki państwa na sport – Eurostat
'''
url = (
    "https://ec.europa.eu/eurostat/api/dissemination/"
    "sdmx/2.1/data/gov_10a_exp/"
    "A.PC_GDP.S13.GF0801.TE."
    "?format=TSV"
    "&startPeriod=1990"
    "&endPeriod=2025"
)

response = requests.get(
    url,
    timeout=120
)

response.raise_for_status()

sport_expenditure = pd.read_csv(
    StringIO(response.text),
    sep="\t"
)

sport_expenditure.to_csv(
    "sport_expenditure.csv",
    index=False
)

if os.path.exists("sport_expenditure.csv"):
    os.remove("sport_expenditure.csv")
sport_expenditure.to_csv("sport_expenditure.csv", index=False)
'''