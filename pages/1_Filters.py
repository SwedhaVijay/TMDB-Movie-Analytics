import streamlit as st
from app import get_filtered_movies

st.title("Global filters")
st.caption("Changes here stay active when you open Dashboard.")

min_yr, max_yr = st.session_state["year_bounds"]


def reset_filters():
    st.session_state["filter_genres"] = []
    st.session_state["filter_years"] = (min_yr, max_yr)
    st.session_state["filter_rating"] = 0.0
    st.session_state["filter_lang"] = "All"


col1, col2 = st.columns(2)
with col1:
    st.multiselect("Genres", options=st.session_state["all_genres"], key="filter_genres")
    st.selectbox("Original language", options=st.session_state["all_langs"], key="filter_lang")
with col2:
    st.slider("Release year range", min_value=min_yr, max_value=max_yr, key="filter_years")
    st.slider("Minimum rating", min_value=0.0, max_value=10.0, step=0.1, key="filter_rating")

st.button("Reset filters", on_click=reset_filters)

filtered = get_filtered_movies(
    st.session_state["movies"],
    st.session_state["movie_genres"],
    st.session_state["genres"],
)
st.metric("Matching movies", len(filtered))