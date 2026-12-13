import streamlit as st

st.header("Welcome to Virtual Writing test")
st.divider()
st.write("Provide with following details to begin your test smoothly:")
user_name=st.text_input("Your username : ")
branch=st.radio(
    "Select your branch",
    ["CS","IT"])
if "data" not in st.session_state:
    st.session_state.data=False

roll_num=st.text_input("Your roll number :")
if st.button("Submit the details",type="primary"):
    if user_name and branch and roll_num:
        st.session_state.data=True
if st.session_state.data:
    st.session_state.uniqueID=f"{user_name}_{branch}@12345"
    st.session_state.Token=f"{user_name[::-1]}!@#$%{phone_num[::-1]}"
    st.session_state.name=user_name
    st.switch_page("pages/test.py")
