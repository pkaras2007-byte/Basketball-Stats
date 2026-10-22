from euroleague_api.player_stats import PlayerStats
import pandas as pd
import matplotlib.pyplot as plt

stats = PlayerStats("E")
df = stats.get_player_stats_single_season("traditional", 2025, "RS")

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

# lists with specific column names
id_cols = ["player.name", "player.team.name"]
general_cols =id_cols + ["gamesPlayed","pointsScored", "totalRebounds", "assists", "pir"]
scoring_cols = id_cols + ["pointsScored", "twoPointersAttempted", "twoPointersPercentage", "threePointersAttempted",
                           "threePointersPercentage", "freeThrowsAttempted", "freeThrowsPercentage"]

# returns best n table, based on column stat, rows with only the cols_type cols
def top_n(table, column, n, cols_type):
    return table.sort_values(column, ascending=False).head(n)[cols_type]

# returns the cols_type stats of two players
def compare_player(table, pln1, pln2, cols_type):
    if pln1 in (table["player.name"].values) and pln2 in (table["player.name"].values):
        row1 = table[table["player.name"] == pln1][cols_type]
        row2 = table[table["player.name"] == pln2][cols_type]
        compared = pd.concat([row1,row2]).set_index( "player.name").T
        return compared # A table with players as cols and the stats as rows
    else:
        print("A player name does not exist in the data")

# remove str rows in a table
def remove_str_rows(table):
    rows_to_drop = []
    for index in table.index:
        if isinstance(table.loc[index].iloc[0], str): 
            rows_to_drop.append(index)
    clean_table = table.drop(rows_to_drop)
    return clean_table

# generate two player comparison graph
def graph_comparison(table, pln1, pln2, cols_type):
    compared = compare_player(table, pln1, pln2, cols_type)
    if compared is not None:
        graph = remove_str_rows(compared)

        graph.plot(kind="bar")
        plt.xticks(rotation=45)
        plt.ylabel("Stats")
        plt.title(pln1 +" Compared to " +pln2)
        plt.tight_layout()
        plt.show()

graph_comparison(df, "Kendrick Nunn", "Tyler Dorsey", scoring_cols)
#print(top_n(df, "pointsScored", 10, general_cols))