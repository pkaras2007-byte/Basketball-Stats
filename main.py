from euroleague_api.player_stats import PlayerStats

stats = PlayerStats("E")
df = stats.get_player_stats_single_season("traditional", 2025, "RS")

temp_two = df["twoPointersPercentage"].str.replace("%","").astype(float)
temp_three = df["threePointersPercentage"].str.replace("%","").astype(float)
temp_free = df["freeThrowsPercentage"].str.replace("%","").astype(float)

df["twoPointersPercentage"], df["threePointersPercentage"], df["freeThrowsPercentage"] = temp_two, temp_three,temp_free

id_cols = ["player.name", "player.team.name"]
general_cols =id_cols + ["gamesPlayed","pointsScored", "totalRebounds", "assists", "pir"]
scoring_cols = id_cols + ["pointsScored", "twoPointersAttempted", "twoPointersPercentage", "threePointersAttempted",
                           "threePointersPercentage", "freeThrowsAttempted", "freeThrowsPercentage"]

def top_n(table, column, n, cols_type):
    return table.sort_values(column, ascending=False).head(n)[cols_type]

print(top_n(df, "pointsScored", 5, general_cols))
print(top_n(df, "threePointersPercentage", 5, scoring_cols))

df.to_csv("data/players_table.csv" , index=False)