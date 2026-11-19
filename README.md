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

## Machine learning: player roles (in progress)
### Data & preprocessing
- data: `clustering.py` uses the 2025-2026 regular season stats from the `data/players_table_season2025.csv`
- filter: 181 players with >=14 min average play time and >= 20 games (already filtered by the api), otherwise per40 gets inflated
- features: 11 stats (`role_cols`) that describe roles and not quality (attempts instead of made shots, no percentages / pir / totals). `foulsDrawn` was removed because of correlation with freeThrowsAttempted. See the comment in `stats.py`.
- per40: per-game stats/ playtime per game x 40 so players with the same role look similar regardless of playtime
- standardization: each column becomes (x − mean) / std (mean 0, std 1), because k-means uses distances and without it the columns with bigger numbers (shots) would dominate the small ones (blocks, steals).