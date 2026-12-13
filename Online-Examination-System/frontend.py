import streamlit as st
st.header("Virtual Writing Test")
st.divider()
st.write("""Instructions to attempt this test:
1. You will enter the page where your test would begin. First you need to provide for details requested. 
2. On submitting the details you'll be given your question paper.
3. Using the details provided, your answer sheet would be provided there only below your question paper.
4. Submit your answers using the options provided. Once submitted, it will be filled automatically in your answer sheet.
5. Once submitted, you cannot make any changes in your answers.
6. Your answers filled in answer sheet would be evaluated to give your final score.""")
st.divider()
st.subheader("Tick the checkbox to proceed further:")
read_instr=st.checkbox("I have read all instructions properly")
if read_instr:
    st.switch_page("pages/details.py")
