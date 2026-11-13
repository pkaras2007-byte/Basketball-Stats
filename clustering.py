import pandas as pd

from stats import role_cols

df = pd.read_csv("data/players_table_season2025.csv")

# keep players with atleast 14 min avg playtime, with few minutes the per40 stats get 'inflated'
# the api data already excludes players with fewer than 20 games played
df = df[ df["minutesPlayed"] >= 14 ].set_index("player.name")
per40 = df[role_cols].div(df["minutesPlayed"], axis=0) * 40

z = (per40 - per40.mean()) / per40.std() # z = (x-μ)/σ

def kmeans(z, k, seed):
    centers = z.sample(n=k, random_state=seed)

    iterations = 0
    old_labels = None
    while True:
        distances = pd.DataFrame(index=z.index)
        for i in range(k):
            c = centers.iloc[i]
            distances[i] = (((z-c)**2 ).sum(axis=1) )**0.5

        labels = distances.idxmin(axis= 1)
        iterations += 1
        if labels.equals(old_labels) or iterations==100:
            break
        centers = z.groupby(labels).mean()
        old_labels = labels
    inertia = (distances.min(axis=1) ** 2).sum()    
    return labels, centers, inertia

labels, centers, inertia = kmeans(z, 1, 42)
print(labels.value_counts(), inertia)
