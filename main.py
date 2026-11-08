from euroleague_api.player_stats import PlayerStats
from stats import clean_table

api = PlayerStats("E")
df = api.get_player_stats_single_season("traditional", 2025, "RS")

df = clean_table(df)

# saves the df locally, needs to be below df modifications
df.to_csv("data/players_table.csv" , index=False)

#graph_comparison(df, "Kendrick Nunn", "Tyler Dorsey", scoring_cols)
#print(top_n(df, "pointsScored", 10, general_cols))