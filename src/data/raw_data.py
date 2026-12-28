import pandas as pd

url = "https://raw.githubusercontent.com/ismayc/olympic-moderndive-data/main/athlete_events_through_2026.csv"

olympics = pd.read_csv(url)

olympics.to_csv("olympics.csv", index=False)