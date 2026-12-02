import streamlit as st
import pandas as pd

from stats import id_cols, general_cols, scoring_cols, stat_cols, seasons
from stats import top_n, compare_player, remove_str_rows, graph_comparison

st.title("Euroleague Statistics")

# User picks the season
season_selection = st.selectbox("Season", seasons)
season_csv = f"data/players_table_season{season_selection}.csv"

df = pd.read_csv(season_csv)

st.dataframe(df)

# Requests parameters with wigdets and shows top_n result
col_selection = st.selectbox("Column", stat_cols)
n_selection = st.slider("How many players", 2, 200, 100)
ct = id_cols + [col_selection]
st.dataframe(top_n(df, col_selection, n_selection, ct))

# Requests parameters with wigdets and shows compare_player result
names_ls = sorted (df["player.name"])
pln1 = st.selectbox("Player 1", names_ls)
pln2 = st.selectbox("Player 2", names_ls)

show_ct_selections = ["General", "Scoring", "All"]
ct_selection = st.selectbox("Statistics", show_ct_selections)
if ct_selection == "General":
    selected_cols = general_cols
elif ct_selection == "Scoring":
    selected_cols = scoring_cols
else:
    selected_cols = stat_cols + ["player.name"] # We will use compare_player func that needs the player.name inside


if pln1 == pln2:
    st.warning("! Can not compare the same player")
else:
    st.dataframe (remove_str_rows (compare_player(df, pln1, pln2, selected_cols)))
    if ct_selection != "All":
        st.pyplot(graph_comparison(df, pln1, pln2, selected_cols))
    else:
        st.warning("! Pick general or scoring stats for graph")

# Similar players (ML: K-means roles + nearest neighbours)
from clustering import prepare_data, best_kmeans, similar_players
from clustering import role_names

# Runs only the first time. On every other click Streamlit reuses the saved result
@st.cache_data
def load_roles():
    per40, z = prepare_data("data/players_table_season2025.csv")
    labels3, _, _ = best_kmeans(z, 3, range(10))
    return per40, z, labels3

st.header("Similar players (2025-26)")
st.caption("Players with at least 14 minutes per game. Stats are per 40 minutes.")
per40, z, labels3 = load_roles()

player = st.selectbox("Player", sorted(z.index))
n_similar = st.slider("How many similar players", 1, 10, 5)
st.write(f"Role: **{role_names[labels3.loc[player]]}**")

near = similar_players(z, player, n_similar)
result = per40.loc[[player] + near.index.tolist()].round(1)
result.insert(0, "role", labels3.loc[result.index].map(role_names))
result.insert(0, "distance", [0.0] + near.round(2).tolist())
st.dataframe(result)