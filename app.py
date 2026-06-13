import streamlit as st
import pandas as pd
import pickle

# load pickle files
df = pickle.load(open("courses.pkl", "rb"))
similarity_matrix = pickle.load(open("similarity.pkl", "rb"))
indices = pickle.load(open("indices.pkl", "rb"))

# Title shown
st.title("Course Recommendation System")

# Dropdown of courses
selected_course = st.selectbox("Select a Course", sorted(df["course"].unique()))


# Recommender Function
def recommender(user_selection):

    idx = indices[user_selection]

    similarity_scores = similarity_matrix[idx]

    sorted_indices = similarity_scores.argsort()[::-1]

    top_courses = sorted_indices[1:6]

    recommendations = []

    for course_index in top_courses:

        recommendations.append(
            {
                "Course": df.iloc[course_index]["course"],
                "Partner": df.iloc[course_index]["partner"],
                "Rating": df.iloc[course_index]["rating"],
                "Level": df.iloc[course_index]["level"],
            }
        )

    return pd.DataFrame(recommendations)


# Button
if st.button("Recommend Courses"):
    result = recommender(selected_course)
    st.subheader("Top 5 Recommended Courses")
    st.dataframe(result)
    
st.markdown("---")
st.caption("""Built by Lakshay Gauniyal | Content-Based Course Recommendation System""")
