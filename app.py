import pandas as pd
import streamlit as st
import pickle
import pandas as pd
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    recommend_movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommendor = []
    for i in recommend_movies_list:

        movie_id= i[0]
        # fetch poster from
        recommendor.append(movies.iloc[i[0]].title)

    return recommendor

similarity=pickle.load(open('similarity.pkl','rb'))
movies_dict = pickle.load(open("movies_dict.pkl",'rb'))
movies= pd.DataFrame(movies_dict)
st.title("Movie Recommendor System")

selected_movie_name = st.selectbox(
    'Select movie name',
    movies['title'].values
)

if st.button('Recommend'):

    recommendations= recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)
