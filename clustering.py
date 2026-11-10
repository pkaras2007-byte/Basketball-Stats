import pandas as pd

from stats import role_cols

df = pd.read_csv("data/players_table_season2025.csv")

# keep players with atleast 14 min avg playtime, with few minutes the per40 stats get 'inflated'
# the api data already excludes players with fewer than 20 games played
df = df[ df["minutesPlayed"] >= 14 ].set_index("player.name")
per40 = df[role_cols].div(df["minutesPlayed"], axis=0) * 40

z = (per40 - per40.mean()) / per40.std() # z = (x-μ)/σ

centers = z.sample(n=4, random_state=42)
c = centers.iloc[0]

d = (((z-c)**2 ).sum(axis=1) )**0.5

print(len(d))
print(d.loc[centers.index[0]])
print(centers)