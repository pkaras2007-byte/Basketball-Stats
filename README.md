# Basketball-Stats

## Project description
This project uses previous euroleague seasons' stats in order to compare players. The user has the ability to choose from the 2023, 2024, 2025 seasons (2025 = season 25-26) for stats. It is supposed to help compare players by generating specific tables and graphs.

## Installation
```
py -m pip install -r requirements.txt
```

## How to run
```
py -m streamlit run app.py
```

And the following downloads the 3 seasons data. Run only when new or updated stats are needed
```
py main.py
```

## Files
- app.py The executable file that uses streamlit to show results to user
- main.py Downloads and fixes the main table with every stat to the desired form. Save them as .csv. Seasons changes from the list seasons in stats.py
- stats.py Contains lists with seasons and column names. Also has cleaning, ranking, comparing and graphing functions
- clustering.py Implements the ML part of the project (see Machine learning: player roles)
- data/ Contains the players_table_season<year>.csv - one csv file for each season

## Machine learning: player roles
### Data & preprocessing
- data: `clustering.py` uses the 2025-2026 regular season stats from the `data/players_table_season2025.csv`
- filter: 181 players with >=14 min average play time and >= 20 games (already filtered by the api), otherwise per40 gets inflated
- features: 11 stats (`role_cols`) that describe roles and not quality (attempts instead of made shots, no percentages / pir / totals). `foulsDrawn` was removed because of correlation with freeThrowsAttempted. See the comment in `stats.py`.
- per40: per-game stats/ playtime per game x 40 so players with the same role look similar regardless of playtime
- standardization: each column becomes (x − mean) / std (mean 0, std 1), because k-means uses distances and without it the columns with bigger numbers (shots) would dominate the small ones (blocks, steals).

### Method
- K-means written from scratch with pandas (`kmeans` in `clustering.py`): k random players as starting centres, each player goes to the nearest centre (Euclidean distance on the standardized stats), each centre moves to the mean of its players, repeat until no player changes cluster.
- Every k is run with 10 seeds and the solution with the lowest inertia (sum of squared distances to the own centre) is kept (`best_kmeans`).

### Choosing k
![Elbow method](images/elbow.png)

- Inertia for k = 1…8: 1980, 1540, 1244, 1150, 1077, 1013, 976, 923. The big drops stop after k = 3 (elbow).
- With k = 4 the extra cluster has no clear basketball role and changes with the seed (checked with `pd.crosstab` between two k = 4 solutions), while the other three clusters stay the same.
- Chosen: **k = 3**.

### Validation
The from-scratch K-means was checked against scikit-learn's `KMeans` (in Google Colab, because scikit-learn does not run on my machine): same inertia (1244.2) and identical clusters (adjusted Rand index = 1.0).

### Results: three roles
Mean stats per 40 minutes in each cluster:

| Stat (per 40') | Role player (80) | Creator / ball handler (59) | Big man (42) |
|---|---|---|---|
| 2-pt attempts | 5.4 | 8.8 | 9.6 |
| 3-pt attempts | 5.7 | 7.3 | 1.9 |
| Free throw attempts | 2.7 | 4.9 | 4.8 |
| Offensive rebounds | 1.7 | 0.9 | 3.5 |
| Defensive rebounds | 4.1 | 3.4 | 5.8 |
| Assists | 2.9 | 6.3 | 2.0 |
| Turnovers | 1.7 | 3.2 | 2.4 |
| Blocks | 0.3 | 0.2 | 1.3 |
| Fouls | 4.0 | 3.6 | 5.1 |

- **Role players:** play off the ball, shoot threes, few turnovers (e.g. Papanikolaou, Abass, Ntilikina).
- **Creators / ball handlers:** most assists and turnovers, take many shots (e.g. Calathes, Nowell, Milton, Laprovittola).
- **Big men:** rebounds, blocks, fouls, almost no threes attempted (e.g. Birch, Massa, Mitoglou).

### Similar players
`similar_players` finds the players with the smallest distance to a chosen player (nearest neighbours in the standardized space). It is shown in the app ("Similar players" section). For scale: ≈1.5 is very close, ≈4.7 is the typical distance between two random players.
- **Nick Calathes** is a Creator, but 4 of his 5 nearest neighbours are Role players (Hollatz 1.87, Walkup 1.94…): a player on the border between two roles.
- **Nikola Milutinov** has no close neighbour (nearest: Nebo at 3.14): a rare profile for a centre (very few fouls, many free throws).

### Findings
- Basketball roles are a **continuous spectrum**, not separate boxes: many players lie between clusters and the k = 4 solution is not just a split of the k = 3 one.
- Clusters give the rough role and nearest neighbours give the detail inside the role and show border players and outliers.

### Limitations
- One season (2025-26) and only rotation players (≥14 min, ≥20 games).
- Stats describe style, not quality (no percentages): "similar" means a similar role, not an equally good player.
- All 11 stats have equal weight, and K-means assumes roughly round clusters of similar size.

### Next steps
- Use all seasons together (one row per player-season) to see how a player's role changes.
- Predict next season's PIR (Experiment 2).