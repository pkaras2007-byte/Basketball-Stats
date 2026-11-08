from euroleague_api.player_stats import PlayerStats
from stats import clean_table

api = PlayerStats("E")

# downloads, cleans and saves 3 seasons of stats
seasons = [2023, 2024, 2025]
for season in seasons:
    df = api.get_player_stats_single_season("traditional", season, "RS")
    df = clean_table(df)
    df.to_csv(f"data/players_table_season{season}.csv" , index=False)
    print(f"Season {season} stats saved")

#graph_comparison(df, "Kendrick Nunn", "Tyler Dorsey", scoring_cols)
#print(top_n(df, "pointsScored", 10, general_cols))