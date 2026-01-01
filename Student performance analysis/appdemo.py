import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

#load the saved model
model_path='C:\Users\Sugam Sharma\Desktop\KECbootcamp\Student performance analysis\ML_MODEL\knn_model.pkl'
model=joblib.load(model_path)

#Extract feature names from the model if they are available
try:
    expected_columns =model.feature_names_in_
except AttributeError:
    st.error("The model does not contain feature names.Please ensure the model is trained with the feature names.")

    def main():
        #Set the title of the web app
        st.title('Student Pass/Fail Prediction')

# Add a description
st.write('Enter student information to predict pass or fail.')

# Create columns for layout
col1, col2 = st.columns([2,1])
with col1:
    st.subheader('Student Information')

    # Add input fields for features
    student_name = st.text_input('Student Name')
    sex= st.selectbox("Student's Sex", ['Female','Male'])
    age= st.slider("Student's Age", 15, 22, 17)
    address = st.selectbox("Home Address Type ", ['Urban','Rural'])
    famsize =st.selectbox("Family Size", ['3 or less', 'More than 3'])
    Pstatus = st.selectbox("Parents' Cohabitation Status",['Living Together', 'Apart'])
    Medu = st.slider("Mother's Education Level", 0,4,2)
    Fedu = st.slider("Father's Education level", 0,4,2)
    Mjob = st.selectbox("Mother's Job", ['Teacher','Health care','Services','At Home','Others'])
    Fjob = st.selectbox("Father's Job",['Teacher','Healthcare','Services','At Home', 'Others'])
    reason = st.selection[""]