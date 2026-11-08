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
- data/ Contains the players_table_season<year>.csv - one csv file for each season