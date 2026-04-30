import streamlit as st
import plotly.express as px
import pandas as pd
import os


st.set_page_config(page_title="Event Registration Form",layout="centered")

#----Title And Description---#

tab1,tab2, tab3=st.tabs(["Registration Form","Stats","Information"])



CSV_FILE = "user_data.csv"

def save_to_csv (name,email,cnic,contact,age,gender):

    new_data = pd.DataFrame({
        "Name":[name],
        "Email":[email],
        "CNIC":[cnic],
        "Contact":[contact],
        "Age":[age],
        "Gender":[gender],
    })


    if os.path.exists(CSV_FILE):

        existing_data= pd.read_csv(CSV_FILE)
        updated_data = pd.concat([existing_data,new_data], ignore_index=True)
        updated_data.to_csv(CSV_FILE, index=False)
    else:
        new_data.to_csv(CSV_FILE,index=False)
    
    return True

with tab1:
    st.title("Event Regestration Form")
    with st.form("Event Registration"):
        name=st.text_input("Name", placeholder="Enter your Name")
        email=st.text_input("Email", placeholder="Enter your email")
        cnic=st.text_input("CNIC", placeholder="for ex: 44404-0339476-9")
        contact=st.text_input("Contact", placeholder="for ex: +92 03191259599")
        age=st.number_input(label="Age",min_value=18,max_value=60) 
        gender=st.selectbox(label="Gender",options=["Male","Female"])

        
        submitted=st.form_submit_button("Submit")

        if submitted:

            if not name or not email or not cnic or not contact or not age or not gender:
                st.error("Please Fill all the fields")
            else:

                if save_to_csv(name,email,cnic,contact,age,gender):
                    st.success("Registration for the Event has been saved")
                    st.balloons()
                    
                else:
                    st.error("Error Saving Data")

with tab2:
    st.header("Information")
    if  st.button("View Saved Data"):
        if os.path.exists(CSV_FILE):
            data=pd.read_csv(CSV_FILE)
            st.dataframe(data)

            csv=data.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="user_data.csv",
                mime="text/csv"
            )
        else:
            st.info("No Data saved yet")

with tab3:
    col1,col2,col3,col4 =st.columns(4)


    data=pd.read_csv(CSV_FILE)
    col1.metric(label="Total Registration",value=data["CNIC"].nunique())

    col2.metric(label="Average Age",value=data["Age"].mean())

    col3.metric(label="Total Male", value=(data["Gender"]=="Male").sum())

    col4.metric(label="Total Female", value=(data["Gender"]=="Female").sum())

    df1=data["Gender"].value_counts().reset_index()
    st.dataframe(df1)

    fig=px.bar(df1,x="Gender",y="count",color="Gender")
    st.plotly_chart(fig)

    fig=px.pie(df1,names="Gender",values="count",color="Gender")
    st.plotly_chart(fig)
