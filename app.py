import streamlit as st
import pandas as pd
import pickle
import requests



def recommend(movie):
    movie_index = movies[movies['title']== movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]

    recommendations = []
    for i in movies_list:
        recommendations.append(movies.iloc[i[0]].title)
    return recommendations


st.title('Movie Recommender')

similarity = pickle.load(open('similarities.pkl', 'rb'))

movies_dict = pickle.load(open('movies.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)


selected_movie_name = st.selectbox(
    'Which movie do you want to recommend',
    movies['title'].values
)

if st.button('recommend'):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)