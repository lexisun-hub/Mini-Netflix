Movies = [
    {
        "Title": "Kpop Demon Hunter",
        "Year": 2025,
        "Poster": "https://static0.polygonimages.com/wordpress/wp-content/uploads/2025/07/KPop-Demon-Hunters-Netflix.jpg?q=70&fit=crop&w=1140&dpr=1",
        "Summary": "A K-pop girl group called HuntrX who fight demons to save the world",
        "url": "https://www.youtube.com/watch?v=3JTVQTk36R8"
    }, 
    {
        "Title": "Charlie and the Chocolate Factory",
        "Year": 2005,
        "Poster": "https://www.google.com/url?sa=i&url=https%3A%2F%2Fwww.posterazzi.com%2Fcharlie-and-the-chocolate-factory-movie-poster-11-x-17-item-mov291539%2F%3Fsrsltid%3DAfmBOoqYof8ZcTAYVWomSVJCF3IiG0UQ31YrM_TryC4gV6HBnZ76EOqs&psig=AOvVaw2byqyIqDm7PFKAxTpnjI7D&ust=1759083854266000&source=images&cd=vfe&opi=89978449&ved=0CBYQjRxqFwoTCLjZkaLI-Y8DFQAAAAAdAAAAABAE",
        "Summary": "Young Charlie Bucket and his Grandpa Joe join a small group of contest winners who get to tour the magical and mysterious factory of eccentric candy maker Willy Wonka",
        "url": "https://www.youtube.com/watch?v=3JTVQTk36R8"
    }
]
import streamlit as st

st.set_page_config(page_title = "Mini Netflix", layout="wide")
st.title("🍿 Mini Netflix")

st.sidebar.header("Search and Filters")
query = st.sidebar.text_input("Search Title or Year:","")
year_filter = st.sidebar.slider("Year Range: ",2000,2025,(2000,2025))

def search_movies(query, year_range):
    query_lower = query.lower()
    start_year, end_year = year_range
    return[
        movie
        for movie in Movies
        if query_lower in movie['Title'].lower()
        and start_year <= movie['Year'] <= end_year
        
    ]

if query:
    filtered = search_movies(query, year_filter)
else:
    filtered = search_movies("", year_filter)

for movie in filtered:
    st.image(movie["Poster"], use_container_width=True)
    st.subheader(f"{movie['Title']}({movie['Year']})")
    st.caption(movie["Summary"])
    if st.button(f"▶️ Play{movie['Title']}", key = movie["Title"]):
        st.video(movie["url"])

