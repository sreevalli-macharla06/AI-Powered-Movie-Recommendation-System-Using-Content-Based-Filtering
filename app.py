import streamlit as st
import pickle
import requests

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="CINEMATCH",
    page_icon="🎬",
    layout="wide"
)

# ---------------------------
# CUSTOM CSS
# ---------------------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
}

/* Main Title */
.main-title {
    text-align:center;
    color:#00BFFF;
    font-size:50px;
    font-weight:bold;
}

/* Subtitle */
.sub-title {
    text-align:center;
    color:white;
    font-size:22px;
}

/* Button */
.stButton > button {
    background-color:#1E90FF;
    color:white;
    border-radius:12px;
    font-size:18px;
    height:55px;
    width:100%;
    border:none;
}

/* Movie Title */
.movie-title {
    color:white;
    font-size:28px;
    font-weight:bold;
}

/* Rating & Year */
.movie-info {
    color:white;
    font-size:18px;
}

/* Overview */
.overview {
    color:#D3D3D3;
    font-size:15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# TITLE
# ---------------------------
st.markdown(
    """
    <div class="main-title">
        🎬 CINEMATCH 🍿
    </div>
    <div class="sub-title">
        Discover Movies You'll Love
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------------------
# LOAD PKL FILES
# ---------------------------
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ---------------------------
# TMDB API KEY
# ---------------------------
API_KEY = "f51038f5f4e420f6ff38ea868dcdc2e4"

# ---------------------------
# FETCH MOVIE DETAILS
# ---------------------------
import requests
import time

import requests
import time

def fetch_movie_details(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}"

    for _ in range(5):  # try up to 5 times
        try:
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=30
            )

            if response.status_code == 200:
                data = response.json()

                poster_path = data.get("poster_path")

                poster = (
                    f"https://image.tmdb.org/t/p/w500{poster_path}"
                    if poster_path else None
                )

                rating = data.get("vote_average", "N/A")

                release_date = data.get("release_date", "")
                year = release_date[:4] if release_date else "N/A"

                overview = data.get("overview", "Overview not available")

                return poster, rating, year, overview

        except:
            time.sleep(2)

    return None, "N/A", "N/A", "Overview not available"
# ---------------------------
# RECOMMENDATION FUNCTION
# ---------------------------
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names = []
    posters = []
    ratings = []
    years = []
    overviews = []

    for i in movie_list:

        movie_id = movies.iloc[i[0]].movie_id

        names.append(
            movies.iloc[i[0]].title
        )

        poster, rating, year, overview = fetch_movie_details(movie_id)

        posters.append(poster)
        ratings.append(rating)
        years.append(year)
        overviews.append(overview)

    return names, posters, ratings, years, overviews

# ---------------------------
# MOVIE SELECTOR
# ---------------------------
selected_movie = st.selectbox(
    "Choose a Movie",
    movies['title'].values
)

# ---------------------------
# BUTTON
# ---------------------------
if st.button("🎥 Recommend Movies"):

    names, posters, ratings, years, overviews = recommend(selected_movie)

    cols = st.columns(5)

    for idx, col in enumerate(cols):

        with col:

            st.image(posters[idx])

            st.markdown(
                f"""
                <div class='movie-title'>
                {names[idx]}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class='movie-info'>
                ⭐ Rating: {ratings[idx]}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class='movie-info'>
                📅 Year: {years[idx]}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class='overview'>
                {overviews[idx][:120]}...
                </div>
                """,
                unsafe_allow_html=True
            )