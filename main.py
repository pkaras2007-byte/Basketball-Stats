from euroleague_api.player_stats import PlayerStats

stats = PlayerStats("E")
df = stats.get_player_stats_single_season("traditional", 2025, "RS")

columns = ["player.name", "player.team.name", "gamesPlayed",
           "pointsScored", "totalRebounds", "assists", "pir"]

def top_n(table, column, n):
    return table.sort_values(column, ascending=False).head(n)[columns]

print(top_n(df, "pir", 5))