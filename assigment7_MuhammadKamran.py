import streamlit as st
import pandas as pd
import numpy as np

#Title
st.title("Welcome to My Page")

#input
output=st.text_input("Please Enter Your Name")
if output:
    st.write(f"Hi,{output}!! Welcome to My World")

#slider
rate=st.slider("Kindly rate my Page:",0,10,5)
st.write(f"{output} Your rating for my page is {rate}")

#SelectBox
select=["Back Ground","Theme","Header","Writing"]
options=st.selectbox("Choose what you like on page:",select)
st.write(f"You Selected {options}")

#DataFrame
df=pd.DataFrame({
    "First Column": [1,2,3,4,5,6,7,8,9,10],
    "Second Column": [10,20,30,40,50,60,70,80,90,100]
})
#Display Data Frame
st.write("Here is the DataFrame",df)

#Create a Bar Chart
chart_data=pd.DataFrame(
    np.random.randn(25,4),columns=['A','B','C','D']
)
st.bar_chart(chart_data)