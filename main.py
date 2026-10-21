from euroleague_api.player_stats import PlayerStats
import pandas as pd
import matplotlib.pyplot as plt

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

# returns best n table, based on column stat, rows with only the cols_type cols
def top_n(table, column, n, cols_type):
    return table.sort_values(column, ascending=False).head(n)[cols_type]

# prints the cols_type stats of two players
def compare_player(table, pln1, pln2, cols_type):
    if pln1 in (table["player.name"].values) and pln2 in (table["player.name"].values):
        row1 = table[table["player.name"] == pln1][cols_type]
        row2 = table[table["player.name"] == pln2][cols_type]
        compared = pd.concat([row1,row2]).set_index( "player.name").T
        print(compared)
    else:
        print("A player name does not exist in the data")

top10 =  top_n(df, "pointsScored", 10, general_cols)

plt.bar(top10["player.name"], top10["pointsScored"])
plt.xticks(rotation=45)
plt.tight_layout()
plt.title("Top 10 avg scorings")
plt.ylabel("Avg Points")
plt.show()