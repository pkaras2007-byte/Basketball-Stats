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

row1 = df[df["player.name"] == "FOURNIER, EVAN"][general_cols]
row2 = df[df["player.name"] == "MONTERO, JEAN"][general_cols]
compared = pd.concat([row1,row2]).set_index( "player.name").T.drop("player.team.name")

compared.plot(kind="bar")
plt.xticks(rotation=0)
plt.ylabel("Stats")
plt.title("Compared stats")
plt.tight_layout()
plt.show()