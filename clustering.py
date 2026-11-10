import pandas as pd

from stats import top_n
from stats import role_cols

df = pd.read_csv("data/players_table_season2025.csv")

# keep players with atleast 14 min avg playtime, with few minutes the per40 stats get 'inflated'
# the api data already excludes players with fewer than 20 games played
df = df[ df["minutesPlayed"] >= 14 ].set_index("player.name")
per40 = df[role_cols].div(df["minutesPlayed"], axis=0) * 40

print(top_n(per40, "offensiveRebounds", 5, role_cols))
print(top_n(per40, "assists", 5, role_cols))