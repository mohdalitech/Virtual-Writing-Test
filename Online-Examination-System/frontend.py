import streamlit as st
st.header("Virtual Writing Test")
st.divider()
st.write("""Steps to attempt this test:
1. You will enter the page where your test would begin. First you need to provide for details requested. 
2. These details verifies your presence in the test
3. On submitting and verifying details you'll be given your question paper, details to be used during the test
4. Using the details provided, your answer sheet would be provided there only below your question paper
5. Submit your answers there in answer sheet and submit it using button provided
6. AI would evaluate your answers to give final score.""")
st.divider()
st.subheader("Check the checkbox to proceed further:")
read_instr=st.checkbox("I have read all instructions properly")
if read_instr:
    st.switch_page("pages/details.py")
