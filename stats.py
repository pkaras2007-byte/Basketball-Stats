import pandas as pd
import matplotlib.pyplot as plt

# Useful lists
seasons = [2025, 2024, 2023]
id_cols = ["player.name", "player.team.name"]
general_cols =id_cols + ["gamesPlayed","pointsScored", "totalRebounds", "assists", "pir"]
scoring_cols = id_cols + ["pointsScored", "twoPointersAttempted", "twoPointersPercentage", "threePointersAttempted",
                           "threePointersPercentage", "freeThrowsAttempted", "freeThrowsPercentage"]
stat_cols = ["playerRanking", "gamesPlayed", "gamesStarted", "minutesPlayed", "pir", "pointsScored",
            "twoPointersMade", "twoPointersAttempted", "twoPointersPercentage", "threePointersMade",
            "threePointersAttempted", "threePointersPercentage", "freeThrowsMade", "freeThrowsAttempted",
            "freeThrowsPercentage", "offensiveRebounds", "defensiveRebounds", "totalRebounds", "assists",
            "steals", "turnovers", "blocks", "blocksAgainst", "foulsCommited", "foulsDrawn"]

role_cols = ["twoPointersAttempted", "threePointersAttempted", "freeThrowsAttempted",
            "offensiveRebounds", "defensiveRebounds", "assists", "steals", "turnovers", "blocks",
            "blocksAgainst", "foulsCommited",]  # Keep only stats that show role not quality (pir,...)
                                                # Pecentages cant be divided eith the minutes (twoPointersPercentage,...)
                                                # No stats have corellation ≈ 1 (foulsDrawn-freeThrowsAttempted,...)

# converts the percentages to float and converts the player.name to "Panagiotis Kalaitzakis"
def clean_table(table):

    pct_cols = ["freeThrowsPercentage", "twoPointersPercentage", "threePointersPercentage"]
    for col in pct_cols:
        table[col] = table[col].str.replace("%","").astype(float)

    names = table["player.name"]
    clean_names =[]
    for name in names:
        parts = name.split(", ")
        name = (parts[1] + " " + parts[0]).title()
        clean_names.append(name)
    table["player.name"] = clean_names

    return table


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

        fig, ax = plt.subplots()
        graph.plot(kind="bar", ax=ax)
        ax.tick_params(axis="x", rotation=45)
        ax.set_ylabel("Stats")
        ax.set_title(pln1 +" Compared to " +pln2)
        plt.tight_layout()
        return fig

#test