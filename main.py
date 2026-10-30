from euroleague_api.player_stats import PlayerStats
import pandas as pd
import matplotlib.pyplot as plt

from stats import top_n, compare_player, remove_str_rows, graph_comparison
from stats import id_cols, general_cols, scoring_cols

api = PlayerStats("E")
df = api.get_player_stats_single_season("traditional", 2025, "RS")

# converts the percentages to float
pct_cols = ["freeThrowsPercentage", "twoPointersPercentage", "threePointersPercentage"]
for col in pct_cols:
    df[col] = df[col].str.replace("%","").astype(float)

# converts the player.name to "PANAGIOTIS KALAITZAKIS"
names = df["player.name"]
clean_names =[]
for name in names:
    parts = name.split(", ")
    name = (parts[1] + " " + parts[0]).title()
    clean_names.append(name)
df["player.name"] = clean_names

# saves the df locally, needs to be below df modifications
df.to_csv("data/players_table.csv" , index=False)

#graph_comparison(df, "Kendrick Nunn", "Tyler Dorsey", scoring_cols)
#print(top_n(df, "pointsScored", 10, general_cols))