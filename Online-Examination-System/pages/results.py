import streamlit as st
import time
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
st.header("Your filled answer sheet :")
output_path=BASE_DIR / "filled_answer_sheet.pdf"
st.pdf(output_path,height=600)

sec_a_mark=0
section_a=[]
section_a.clear()
sec_b_mark=0
section_b=[]
section_b.clear()
#evaluation of section A:
if(st.session_state.saved_sec_a_1.lower().strip()=="yes"):
    sec_a_mark=1
else:
    sec_a_mark=0
section_a.append(sec_a_mark)
if(st.session_state.saved_sec_a_2.lower().strip()=="something else"):
    sec_a_mark=1
else:
    sec_a_mark=0
section_a.append(sec_a_mark)
if(st.session_state.saved_sec_a_3.lower().strip()=="no"):
    sec_a_mark=1
else:
    sec_a_mark=0
section_a.append(sec_a_mark)
if(st.session_state.saved_sec_a_4.lower()==""):
    section_a.append(1)
if(st.session_state.saved_sec_a_5.lower().strip()=="mysql connector"):
    sec_a_mark=1
else:
    sec_a_mark=0
section_a.append(sec_a_mark)
st.subheader("Section A Scores : ")
col1,col2,col3,col4,col5=st.columns(5)
cols=[col1,col2,col3,col4,col5]
for i in range(0,5):
    with cols[i]:
        st.write(f"<u>Question{i+1}</u>",unsafe_allow_html=True)
        st.write(f"Score : {section_a[i]}")

#evaluation of section B:
if(st.session_state.saved_sec_b_1.lower().strip()=="no"):
    sec_b_mark+=5
else:
    sec_b_mark=0
section_b.append(sec_b_mark)
if(st.session_state.saved_sec_b_2.lower().strip()=="yes 375"):
    sec_b_mark=5
else:
    sec_b_mark=0
section_b.append(sec_b_mark)
if(st.session_state.saved_sec_b_3.lower()==""):
    section_b.append(0)
if(st.session_state.saved_sec_b_4.lower()==""):
    section_b.append(0)
if(st.session_state.saved_sec_b_5.lower().strip()=="query1"):
    sec_b_mark=5
else:
    sec_b_mark=0
section_b.append(sec_b_mark)
st.divider()
st.subheader("Section B Scores : ")
col1,col2,col3,col4,col5=st.columns(5)
cols=[col1,col2,col3,col4,col5]
for i in range(0,5):
    with cols[i]:
        st.write(f"<u>Question{i+1}</u>",unsafe_allow_html=True)
        st.write(f"Score : {section_b[i]}")
st.divider()
st.subheader(f"Total Score : {sum(section_a)+sum(section_b)}/20")
