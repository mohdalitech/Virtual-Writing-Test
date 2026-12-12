import streamlit as st
st.header("Details Verification")
st.divider()
unique_id=st.text_input("Enter your unique id :")
token=st.text_input("Enter the token provided :")
if "verify" not in st.session_state:
    st.session_state.verify=False
if st.button("Verify the details",type="primary"):
    if unique_id and token:
        st.session_state.verify=True
if st.session_state.verify:
    if unique_id==st.session_state.uniqueID and token==st.session_state.Token:
        st.success("Your details are verified successfully..! You can now begin your test..")
        st.switch_page("pages/test.py")
    else:
        st.error("Your details are not correct..! Try again later..")