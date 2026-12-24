import plotly.express as px
import streamlit as st
from app import get_filtered_movies

st.title("Reel Insights dashboard")

movies = st.session_state["movies"]
genres = st.session_state["genres"]
movie_genres = st.session_state["movie_genres"]
cast = st.session_state["cast"]

filtered = get_filtered_movies(movies, movie_genres, genres)
f_ids = set(filtered["movie_id"])
mg_full = movie_genres.merge(genres, on="genre_id", how="left")
f_genres = mg_full[mg_full["movie_id"].isin(f_ids)]
f_cast = cast[cast["movie_id"].isin(f_ids)]

k1, k2, k3, k4 = st.columns(4)
k1.metric("Movies", len(filtered))
k2.metric("Genres", f_genres["genre_name"].nunique())
k3.metric("Actors", f_cast["person_id"].nunique())
k4.metric("Avg rating", f"{filtered['vote_average'].mean():.2f}" if len(filtered) else "0.00")

if filtered.empty:
    st.warning("No movies match your filters. Open **Filters** to widen your selection.")
    st.stop()

left, right = st.columns(2)
with left:
    top10 = filtered.sort_values("revenue", ascending=False).head(10)
    fig_rev = px.bar(top10, x="revenue", y="title", orientation="h", title="Top 10 movies by revenue")
    fig_rev.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_rev, width="stretch")

with right:
    g_counts = f_genres["genre_name"].value_counts().reset_index()
    g_counts.columns = ["genre_name", "count"]
    fig_gen = px.pie(g_counts, names="genre_name", values="count", hole=0.4, title="Genre share")
    st.plotly_chart(fig_gen, width="stretch")

valid_fin = filtered[(filtered["budget"] > 0) & (filtered["revenue"] > 0)]
if not valid_fin.empty:
    fig_sc = px.scatter(
        valid_fin,
        x="budget",
        y="revenue",
        hover_name="title",
        title="Budget vs revenue (non-zero records)",
    )
    st.plotly_chart(fig_sc, width="stretch")
else:
    st.info("No movies in this filtered slice have both non-zero budget and revenue.")

top_genre = g_counts.iloc[0]["genre_name"] if not g_counts.empty else "N/A"
top_movie = filtered.sort_values("revenue", ascending=False).iloc[0]["title"]
st.info(
    f"**Takeaway:** **{top_genre}** leads this slice of {len(filtered)} movies, "
    f"with an average rating of **{filtered['vote_average'].mean():.2f}** and top earner **{top_movie}**."
)