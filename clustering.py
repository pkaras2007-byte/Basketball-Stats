import pandas as pd
import matplotlib.pyplot as plt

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

inertias =[]
for k in range(1, 9):
    inertia_min = float("inf")
    for seed in range(10):
        labels, centers, inertia = kmeans(z, k, seed)
        if inertia < inertia_min: inertia_min = inertia
    inertias.append(inertia_min)

plt.plot(range(1, 9), inertias, marker="o")
plt.title("Elbow method")
plt.xlabel("k (number of clusters)")
plt.ylabel("Inertia")
plt.show()