import streamlit as st
import pywhatkit
st.header("Welcome to Virtual Writing test")
st.divider()
st.write("Provide with following details to begin your test smoothly:")
user_name=st.text_input("Your username : ")
branch=st.radio(
    "Select your branch",
    ["CS","IT"])
if "data" not in st.session_state:
    st.session_state.data=False

phone_num=st.text_input("Your phone number :")
if st.button("Submit the details",type="primary"):
    if user_name and branch and phone_num:
        st.session_state.data=True
if st.session_state.data:
    pywhatkit.sendwhatmsg_instantly(
        phone_no=f"+91{phone_num}",
        message=f"""Use the following details when asked during the test
Name : {user_name}
Branch : {branch}
UniqueID : {user_name}_{branch}@12345
Token : {user_name[::-1]}!@#$%{phone_num[::-1]}
        """
        )
    st.session_state.uniqueID=f"{user_name}_{branch}@12345"
    st.session_state.Token=f"{user_name[::-1]}!@#$%{phone_num[::-1]}"
    st.session_state.name=user_name
    st.switch_page("pages/verify_details.py")
