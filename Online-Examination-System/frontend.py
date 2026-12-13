import streamlit as st
st.header("Virtual Writing Test")
st.divider()
st.write("""Steps to attempt this test:
1. You will enter the page where your test would begin. First you need to provide for details requested. 
2. On submitting and verifying details you'll be given your question paper, details to be used during the test.
3. Using the details provided, your answer sheet would be provided there only below your question paper.
4. Submit your answers using the options provided. Once submitted, it will be filled automatically in your answer sheet.
5. Your answers filled in answer sheet would be evaluated to give your final score.""")
st.divider()
st.subheader("Check the checkbox to proceed further:")
read_instr=st.checkbox("I have read all instructions properly")
if read_instr:
    st.switch_page("pages/details.py")
