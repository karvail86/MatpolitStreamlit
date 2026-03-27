import requests
import streamlit as st

api_url = "http://127.0.0.1:8000/predict"

st.title('Maybe ball in writing score')

gender = st.selectbox('Пол:, ', ['male', 'female'])
race = st.selectbox('Group: ', ['group A', 'group B', 'group C', 'group D', 'group E'])
parental = st.selectbox('Education:, ', ["bachelor's degree", "high school", "master's degree", "some college", "some high school"])

lunch = st.selectbox('Lunch:, ', ['standard', 'free/reduced'])
test = st.selectbox('Test:, ', ['completed', 'none'])
math_score = st.number_input('Ball in math: ', value=0)
reading_score = st.number_input('Ball in reading: ', value=0)

student_data = {
    "math_score": math_score,
    "reading_score": reading_score,
    "gender": gender,
    "race_ethnicity": race,
    "parental": parental,
    "lunch": lunch,
    "test": test
}


if st.button('Chek result'):

    try:
        answer = requests.post(api_url, json=student_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result.get('Writing_score')}')
        else:
            st.error(f'Error: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'We cant connect API')