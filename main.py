from euroleague_api.player_stats import PlayerStats

stats = PlayerStats("E")
df = stats.get_player_stats_single_season("traditional", 2025, "RS")

# converts the percentages to float
pct_cols = ["freeThrowsPercentage", "twoPointersPercentage", "threePointersPercentage"]
for col in pct_cols:
    df[col] = df[col].str.replace("%","").astype(float)

# saves the df locally, needs to be below df modifications
df.to_csv("data/players_table.csv" , index=False)

# lists with specific column names
id_cols = ["player.name", "player.team.name"]
general_cols =id_cols + ["gamesPlayed","pointsScored", "totalRebounds", "assists", "pir"]
scoring_cols = id_cols + ["pointsScored", "twoPointersAttempted", "twoPointersPercentage", "threePointersAttempted",
                           "threePointersPercentage", "freeThrowsAttempted", "freeThrowsPercentage"]

# returns best <n> <table>, based on <column> stat, rows with only the <cols_type> cols
def top_n(table, column, n, cols_type):
    return table.sort_values(column, ascending=False).head(n)[cols_type]

print(top_n(df, "pointsScored", 5, general_cols))
print(top_n(df, "threePointersPercentage", 5, scoring_cols))