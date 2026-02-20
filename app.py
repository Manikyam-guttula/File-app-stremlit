import pandas as pd
import streamlit as st
st.title("ML Model Demo")
st.header("prediction System")
st.subheader("Enter Inputs Below")
st.write("This app demonstrates ML Model deployment.")
name=st.text_input("Enter Customer Name")
age=st.number_input("Enter Age",min_value=0,max_value=100)
salary=st.slider("select salary",10000,1000)
gender=st.selectbox("select Gender",["Male","Female"])
education = st.radio("education level",["UG","PG","PHD"])
aggre = st.checkbox("i agree to teras")
upload_file = st.file_uploader("upload image",type=["JPG","PNG"])
if st.button("predict"):
    st.success("Prediction Successful")
    st.warning("Warning")
    st.error("Error,enter vald input")
df=pd.DataFrame({"A":[1,2],"B":[3,4]})
st.dataframe(df)
appoinment=st.date_input("Select the appointment date")
st.write("Appointment Date:",appoinment)
time=st.time_input("Select Appoinment time")
st.write("Appoinment Time:",time)
# To display Accuracy,precision,Recall
st.metric("Accuracy","92%","+2%")
# Image Display CNN projects,Computer Vision
st.image("peacock.png", caption="peacock")
#Audio & Video
# st.audio("<audio file name>")
# st.video("<video file name>")
# Sidebar-for Multi-page apps
st.sidebar.title("Navigation")
page=st.sidebar.selectbox("Choose Page",["Home","Prediction"])
# Layout Control
col1,col2=st.columns(2)
with col1:
    st.write("Left")
with col2:
    st.write("Right")
