from pathlib import Path
import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Reel Insights — TMDB Analytics", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "tmdb_movies.db"

@st.cache_data
def load_tables(db_path: str):
    conn = sqlite3.connect(db_path)
    movies = pd.read_sql_query("SELECT * FROM movies", conn)
    genres = pd.read_sql_query("SELECT * FROM genres", conn)
    movie_genres = pd.read_sql_query("SELECT * FROM movie_genres", conn)
    cast = pd.read_sql_query("SELECT * FROM cast", conn)
    conn.close()

    movies["release_year"] = (
        pd.to_datetime(movies["release_date"], errors="coerce")
        .dt.year.fillna(0)
        .astype(int)
    )
    return movies, genres, movie_genres, cast


def init_state(movies: pd.DataFrame, genres: pd.DataFrame):
    valid_years = movies.loc[movies["release_year"] > 0, "release_year"]
    min_yr = int(valid_years.min()) if not valid_years.empty else 1900
    max_yr = int(valid_years.max()) if not valid_years.empty else 2026

    st.session_state.setdefault("year_bounds", (min_yr, max_yr))
    st.session_state.setdefault("filter_genres", [])
    st.session_state.setdefault("filter_years", (min_yr, max_yr))
    st.session_state.setdefault("filter_rating", 0.0)
    st.session_state.setdefault("filter_lang", "All")
    st.session_state.setdefault("all_genres", sorted(genres["genre_name"].dropna().unique().tolist()))
    st.session_state.setdefault("all_langs", ["All"] + sorted(movies["original_language"].dropna().unique().tolist()))


def get_filtered_movies(movies: pd.DataFrame, movie_genres: pd.DataFrame, genres: pd.DataFrame) -> pd.DataFrame:
    yr_min, yr_max = st.session_state["filter_years"]
    df = movies[
        (movies["release_year"] >= yr_min)
        & (movies["release_year"] <= yr_max)
        & (movies["vote_average"] >= st.session_state["filter_rating"])
    ].copy()

    if st.session_state["filter_lang"] != "All":
        df = df[df["original_language"] == st.session_state["filter_lang"]]

    if st.session_state["filter_genres"]:
        mg_full = movie_genres.merge(genres, on="genre_id", how="left")
        ids = mg_full[mg_full["genre_name"].isin(st.session_state["filter_genres"])]["movie_id"].unique()
        df = df[df["movie_id"].isin(ids)]

    return df


if not DB_PATH.exists():
    st.error(f"Database not found at `{DB_PATH}`. Copy `tmdb_movies.db` into `reel_insights/data/`.")
    st.stop()

movies, genres, movie_genres, cast = load_tables(str(DB_PATH))
init_state(movies, genres)

st.session_state["db_path"] = str(DB_PATH)
st.session_state["movies"] = movies
st.session_state["genres"] = genres
st.session_state["movie_genres"] = movie_genres
st.session_state["cast"] = cast

nav = st.navigation(
    [
        st.Page("pages/1_Filters.py", title="Filters", icon=":material/tune:"),
        st.Page("pages/2_Dashboard.py", title="Dashboard", icon=":material/monitoring:"),
        st.Page("pages/3_Query_Explorer.py", title="Query Explorer", icon=":material/database:"),
    ]
)
nav.run()
