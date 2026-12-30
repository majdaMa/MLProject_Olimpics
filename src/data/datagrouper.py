import pandas as pd
import os

boundary_year = 1860

gdp = pd.read_csv("gdp.csv")
gdp_per_capita = pd.read_csv("gdp_per_capita.csv")
population = pd.read_csv("population.csv")

# Ograniczenie danych
gdp = gdp[gdp["Year"] > boundary_year]
gdp_per_capita = gdp_per_capita[gdp_per_capita["Year"] > boundary_year]
population = population[population["Year"] > boundary_year]

# Łączenie danych ekonomicznych
data = gdp.merge(
    gdp_per_capita,
    on=["Entity", "Code", "Year"],
    how="outer"
)

data = data.merge(
    population,
    on=["Entity", "Code", "Year"],
    how="outer"
)

# Sortowanie
data = data.sort_values(["Code", "Year"])

# Wybieramy wyłącznie kolumny liczbowe, pomijając Year
economic_columns = [
    col for col in data.select_dtypes(include="number").columns
    if col != "Year"
]

# Średnia z poprzednich 4 lat
data[economic_columns] = (
    data.groupby("Code")[economic_columns]
    .transform(
        lambda x: x.shift(1).rolling(
            window=4,
            min_periods=4
        ).mean()
    )
)
if os.path.exists("country_data.csv"):
    os.remove("country_data.csv")
data.to_csv("country_data.csv", index=False)





olympics = pd.read_csv("olympics.csv")
olympics_metadata = pd.read_csv("olympics_metadata.csv")
olympics_medals = pd.read_csv("olympics_medals.csv")
olympics = olympics[olympics["Year"] > boundary_year]
olympics_metadata = olympics_metadata[olympics_metadata["year"] > boundary_year]
olympics_medals = olympics_medals[olympics_medals["year"] > boundary_year]


# Tworzymy osobne kolumny dla każdego typu medalu (1 - tak, 0 - nie)
#olympics['Gold'] = (olympics['Medal'] == 'Gold').astype(int)
#olympics['Silver'] = (olympics['Medal'] == 'Silver').astype(int)
#olympics['Bronze'] = (olympics['Medal'] == 'Bronze').astype(int)
#olympics['Total_Medals'] = olympics['Medal'].notna().astype(int)

# Agregacja danych na poziomie kraju, roku i sezonu 
grouped = olympics.groupby(['NOC', 'Year', 'Season']).agg(
    #Gold_Medals=('Gold', 'sum'),
    #Silver_Medals=('Silver', 'sum'),
    #Bronze_Medals=('Bronze', 'sum'),
    #Total_Medals=('Total_Medals', 'sum'),
    Athletes_Count=('ID', 'nunique'),
    Sports_Count=('Sport', 'nunique'),
    Events_Count=('Event', 'nunique')
).reset_index()

grouped = grouped.merge(
    olympics_metadata[['year', 'season', 'nocs']],
    left_on=['Year', 'Season'],
    right_on=['year', 'season'],
    how='left'
).drop(columns=['year', 'season'])

grouped = grouped.merge(
    olympics_medals[['year', 'noc', 'season','bronze', 'silver', 'gold','total']],
    left_on=['Year', 'NOC', 'Season'],
    right_on=['year', 'noc', 'season'],
    how='left',
).drop(columns=['year', 'noc', 'season'])

if os.path.exists("olympic_grouped.csv"):
    os.remove("olympic_grouped.csv")
grouped.to_csv("olympic_grouped.csv", index=False)


# Kody ISO występujące w danych ekonomicznych
valid_iso_codes = set(data["Code"].dropna().unique())

# Automatyczne przypisanie kodów, które są identyczne
noc_to_iso = {
    noc: noc
    for noc in grouped["NOC"].unique()
    if noc in valid_iso_codes
}

# Ręczne mapowanie kodów olimpijskich na ISO
noc_aliases = {
    "ALG": "DZA",
    "ANG": "AGO",
    "ARU": "ABW",
    "ASA": "ASM",
    "BAH": "BHS",
    "BAN": "BGD",
    "BAR": "BRB",
    "BER": "BMU",
    "BHU": "BTN",
    "BIZ": "BLZ",
    "BOT": "BWA",
    "BRN": "BHR",
    "BRU": "BRN",
    "BUL": "BGR",
    "BUR": "BFA",
    "CAM": "KHM",
    "CAY": "CYM",
    "CGO": "COG",
    "CHA": "TCD",
    "CHI": "CHL",
    "CRC": "CRI",
    "DEN": "DNK",
    "ESA": "SLV",
    "FIJ": "FJI",
    "GAM": "GMB",
    "GBS": "GNB",
    "GEQ": "GNQ",
    "GRN": "GRD",
    "GUA": "GTM",
    "GUI": "GIN",
    "HAI": "HTI",
    "HON": "HND",
    "INA": "IDN",
    "IRI": "IRN",
    "ISV": "VIR",
    "IVB": "VGB",
    "KOS": "XKX",
    "KSA": "SAU",
    "KUW": "KWT",
    "LAT": "LVA",
    "LBA": "LBY",
    "LES": "LSO",
    "LIB": "LBN",
    "MAD": "MDG",
    "MAL": "MYS",
    "MAS": "MYS",
    "MAW": "MWI",
    "MGL": "MNG",
    "MRI": "MUS",
    "MTN": "MRT",
    "MYA": "MMR",
    "NCA": "NIC",
    "NEP": "NPL",
    "NGR": "NGA",
    "NIG": "NER",
    "OMA": "OMN",
    "PAR": "PRY",
    "PHI": "PHL",
    "PLE": "PSE",
    "POR": "PRT",
    "PUR": "PRI",
    "RSA": "ZAF",
    "RHO": "ZWE",
    "SAM": "WSM",
    "SEY": "SYC",
    "SKN": "KNA",
    "SLO": "SVN",
    "SOL": "SLB",
    "SRI": "LKA",
    "SUD": "SDN",
    "TAN": "TZA",
    "TGA": "TON",
    "TOG": "TGO",
    "TPE": "TWN",
    "UAE": "ARE",
    "UAR": "EGY",
    "URU": "URY",
    "VAN": "VUT",
    "VIN": "VCT",
    "VIE": "VNM",
    "VNM": "VNM",
    "WSM": "WSM",
    "YAR": "YEM",
    "YMD": "YEM",
    "ZAM": "ZMB",
    "ZIM": "ZWE",
    "CRO": "HRV",
    "GRE": "GRC",
    "KOS": "OWID_KOS",
    "MON": "MCO",
    "NED": "NLD",
    "SUI": "CHE",

    # Historyczne reprezentacje Niemiec
    "FRG": "DEU",
    "GDR": "DEU",

    # Pozostałe historyczne skróty
    "GER": "DEU",
    "SAA": "DEU",
}

# Dodajemy tylko mapowania, których kody docelowe
# rzeczywiście istnieją w danych ekonomicznych
for noc, iso in noc_aliases.items():
    if iso in valid_iso_codes:
        noc_to_iso[noc] = iso

# Przypisanie kodów ISO do danych olimpijskich
grouped["Code"] = grouped["NOC"].map(noc_to_iso)

unmapped = grouped[grouped["Code"].isna()]["NOC"].unique()

print("NOC bez przypisanego kodu ISO:")
print(unmapped)

final_data = grouped.merge(
    data,
    on=["Code", "Year"],
    how="left"
)


if os.path.exists("olympic_prediction_data.csv"):
    os.remove("olympic_prediction_data.csv")
final_data.to_csv("olympic_prediction_data.csv", index=False)
