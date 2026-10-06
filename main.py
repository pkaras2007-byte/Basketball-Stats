from euroleague_api.player_stats import PlayerStats

stats = PlayerStats("E")
df = stats.get_player_stats_single_season("traditional", 2025, "RS")

columns = ["player.name", "player.team.name", "gamesPlayed",
           "pointsScored", "totalRebounds", "assists", "pir"]

top10 = df[columns].sort_values("pointsScored", ascending=False).head(10)
print(top10.to_string(index=False))