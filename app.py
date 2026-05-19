import streamlit as st
import pypickle

model = pypickle.load("placement_model.pkl")         # load the pickle file

st.title("Placement Prediction")

cgpa = st.slider("CGPA",1.0,10.0,7.0)
apt = st.slider("Apptitude",1,100,55)
cs = st.slider("Communication Skill",1,10,5)
itrs = st.selectbox("Internship",['No','Yes'])
project = st.number_input("Projects",0)
submit = st.button("Predict Placement",type ="primary")

if submit:
    if itrs == "Yes":
        itrs_v = 1
    else:
        itrs_v = 0
    result = model.predict([[cgpa,apt,cs,itrs_v,project]])
    if result[0]== 1:
        st.success("Student can be placed✔️")   # success funtion used for green color
    else:
        st.error("Student can be not placed❌")  # error function used for red color.
