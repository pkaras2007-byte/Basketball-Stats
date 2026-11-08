import streamlit as st
import pandas as pd

from stats import id_cols, general_cols, scoring_cols, stat_cols, seasons
from stats import top_n, compare_player, remove_str_rows, graph_comparison

# User picks the season
season_slction = st.selectbox("Season", seasons)
season_csv = f"data/players_table_season{season_slction}.csv"

df = pd.read_csv(season_csv)
st.title("Euroleague Statistics")
st.dataframe(df)

# Requests parameters with wigdets and shows top_n result
col_selection = st.selectbox("Στήλη", stat_cols)
n_selection = st.slider("Πόσοι παίκτες", 2, 200, 100)
ct = id_cols + [col_selection]
st.dataframe(top_n(df, col_selection, n_selection, ct))

# Requests parameters with wigdets and shows compare_player result
names_ls = sorted (df["player.name"])
pln1 = st.selectbox("Παίκτης 1", names_ls)
pln2 = st.selectbox("Παίκτης 2", names_ls)

show_ct_selections = ["Γενικά", "Σκοράρισμα", "Όλα"]
ct_selection = st.selectbox("Στατιστικά", show_ct_selections)
if ct_selection == "Γενικά":
    selected_cols = general_cols
elif ct_selection == "Σκοράρισμα":
    selected_cols = scoring_cols
else:
    selected_cols = stat_cols + ["player.name"] # We will use compare_player func that needs the player.name inside


if pln1 == pln2:
    st.warning("! Can not compare the same player")
else:
    st.dataframe (remove_str_rows (compare_player(df, pln1, pln2, selected_cols)))
    if ct_selection != "Όλα":
        st.pyplot(graph_comparison(df, pln1, pln2, selected_cols))
    else:
        st.warning("! Pick general or scoring stats for graph")