import pandas as pd
import matplotlib.pyplot as plt

from stats import role_cols

# names of the k=3 roles (cluster numbers come from best_kmeans(z, 3, range(10)))
role_names = {0: "Role player", 1: "Creator / ball handler", 2: "Big man"}


# reads a season csv and returns the per40 role stats and their z-scores
def prepare_data(csv_path):
    df = pd.read_csv(csv_path)
    # keep players with atleast 14 min avg playtime, with few minutes the per40 stats get 'inflated'
    # the api data already excludes players with fewer than 20 games played
    df = df[df["minutesPlayed"] >= 14].set_index("player.name")
    per40 = df[role_cols].div(df["minutesPlayed"], axis=0) * 40
    z = (per40 - per40.mean()) / per40.std() # z = (x-μ)/σ
    return per40, z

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


def best_kmeans(z, k, seeds):
    best_inertia = float("inf")
    for seed in seeds:
        labels, centers, inertia = kmeans(z, k, seed)
        if inertia < best_inertia:
            best_inertia = inertia
            best_labels = labels
            best_centers = centers
    return best_labels, best_centers, best_inertia

def similar_players(z, name, n):
    distances = (((z - z.loc[name]) ** 2).sum(axis=1) ** 0.5)
    distances = distances.sort_values().drop(name).head(n)
    return distances

# runs only with "py clustering.py", not when another file imports this one
if __name__ == "__main__":
    per40, z = prepare_data("data/players_table_season2025.csv")

    inertias = []
    for k in range(1, 9):
        _, _, inertia = best_kmeans(z, k, range(10)) # Keep only inertia val that is needed
        inertias.append(inertia)

    plt.plot(range(1, 9), inertias, marker="o")
    plt.title("Elbow method")
    plt.xlabel("k (number of clusters)")
    plt.ylabel("Inertia")
    plt.savefig("images/elbow.png", dpi=150, bbox_inches="tight")



    # chose k=3: elbow at k=3, and the 4th cluster changes with the seed without a clear basketball role
    labels3, centers3, inertia3 = best_kmeans(z, 3, range(10))
    #print(per40.groupby(labels3).mean().T.round(2))
    #print(labels3.value_counts())
    #print(z.groupby(labels3).mean().T.round(2))
    #for i in range(3):
        #print(labels3[labels3 == i].index[:8])

    # k=3 vs k=4 comparison (evidence for choosing k=3)
    labels4, centers4, inertia4 = best_kmeans(z, 4, range(10))
    #print(pd.crosstab(labels3, labels4))
    #print(z.groupby(labels4).mean().T.round(2))
    #for i in range(4):
        #print(labels4[labels4 == i].index[:8])

    labels42, _, _ = kmeans(z, 4, 42)
    #print(pd.crosstab(labels42, labels4))



    result = similar_players(z, "Nick Calathes", 5)
    print(labels3.loc["Nick Calathes"], labels3.loc[result.index].tolist())