# Basketball-Stats

## Project description
This project uses previous euroleague season stats in order to compare players.
It is supposed to help compare players by generating specific tables and graphs.

## Installation
```
py -m pip install -r requirements.txt
```

## How to run
```
py -m streamlit run app.py
```

## Files
- app.py The executable file that uses streamlit to show results to user
- main.py Imports and fixes the main table with every stat to the desired form. Save them as .csv
- stats.py Implements the functions
- data/ Contains the players_table.csv