import streamlit as st
from pypdf import PdfReader,PdfWriter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

ques_path = BASE_DIR / "assest" / "QuestionsTough.pdf"
ans_path = BASE_DIR / "assest" / "answer_sheet.pdf"
st.header(f"Welcome {st.session_state.name}")
st.divider()
st.subheader("Your question paper is provided below : ")
st.write("<u>Optional Questions :</u> Section A->Q4, Section B->Q3,Q4. No marks are given for optional questions",unsafe_allow_html=True)
st.write("Project directory:", BASE_DIR)
st.write("Directory exists:", BASE_DIR.exists())
st.write("Asset directory exists:", (BASE_DIR / "asset").exists())
st.write("Files inside asset:", list((BASE_DIR / "asset").glob("*")) if (BASE_DIR / "asset").exists() else "Folder missing")
st.write("Question PDF exists:", ques_path.exists())
st.pdf(ques_path,height=400)
st.divider()
if "answer_sheet" not in st.session_state:
    st.session_state.answer_sheet=False
if "answer_visible" not in st.session_state:
    st.session_state.answer_visible=True
if "answer_disable" not in st.session_state:
    st.session_state.answer_disable=False
if "answer_submit" not in st.session_state:
    st.session_state.answer_submit=False
st.subheader("Your Answer Sheet is available here :")


def disable_answer(): #callback function
    st.session_state.answer_disable=True
    st.session_state.answer_visible=False
    st.session_state.answer_submit=True
    for key in ["roll_no", "sec_a_1", "sec_a_2", "sec_a_3",
                "sec_a_4", "sec_a_5", "sec_b_1", "sec_b_2",
                "sec_b_3", "sec_b_4", "sec_b_5"]:
        st.session_state["saved_"+key] = st.session_state[key]

if st.button("Answer Sheet",type="primary",disabled=st.session_state.answer_disable):
    st.session_state.answer_sheet=True
exam_type="theory"
if st.session_state.answer_sheet and st.session_state.answer_visible:
    st.pdf(ans_path,height=400)
    st.write("""
    1. Fill the details inside the pdf through the below input fields: 
    2. Once filled all your answers, you will be displayed your complete answer sheet
    3. You cannot make any changes in the filled answer sheet
    4. It will be used for evaluation""")
    roll_no=st.session_state.rollNo
    st.write("<b>Section A answers :</b>",unsafe_allow_html=True)
    sec_a_ans_1=st.text_input("Type your Answer 1 below :",key="sec_a_1")
    sec_a_ans_2=st.text_input("Type your Answer 2 below :",key="sec_a_2")
    sec_a_ans_3=st.text_input("Type your Answer 3 below :",key="sec_a_3")
    sec_a_ans_4=st.text_input("Type your Answer 4 below :",key="sec_a_4")
    sec_a_ans_5=st.text_input("Type your Answer 5 below :",key="sec_a_5")
    st.divider()
    st.write("<b>Section B answers :</b>",unsafe_allow_html=True)
    sec_b_ans_1=st.text_input("Type your Answer 1 below :",key="sec_b_1")
    sec_b_ans_2=st.text_input("Type your Answer 2 below :",key="sec_b_2")
    sec_b_ans_3=st.text_input("Type your Answer 3 below :",key="sec_b_3")
    sec_b_ans_4=st.text_input("Type your Answer 4 below :",key="sec_b_4")
    sec_b_ans_5=st.text_input("Type your Answer 5 below :",key="sec_b_5")

    if st.button("Submit Your Answers",type="primary",on_click=disable_answer):
        st.session_state.answer_submit=True
        
        
if  st.session_state.answer_submit:
    #inserting data into pdf:
    pdf_data = {
    "text_44r1l": "Mohd Ali",
    "text_52k3c": st.session_state.saved_roll_no,
    "text_60r1j": exam_type,

    "text_47q1f": st.session_state.saved_sec_a_1,
    "text_54n5n": st.session_state.saved_sec_a_2,
    "text_62t2b": st.session_state.saved_sec_a_3,
    "text_78z4i": st.session_state.saved_sec_a_4,
    "text_82d5k": st.session_state.saved_sec_a_5,

    "text_113v8x": st.session_state.saved_sec_b_1,
    "text_127z1e": st.session_state.saved_sec_b_2,
    "text_136y2b": st.session_state.saved_sec_b_3,
    "text_146y8o": st.session_state.saved_sec_b_4,
    "text_159t1n": st.session_state.saved_sec_b_5
}
    reader=PdfReader(ans_path)
    writer=PdfWriter()
    writer.append(reader)
    for page in writer.pages:
        writer.update_page_form_field_values(
        page,
        pdf_data,
        auto_regenerate=False
    )
    with open("filled_answer_sheet.pdf", "wb") as output_file:
        writer.write(output_file)
    st.pdf("filled_answer_sheet.pdf", height=600)
    st.switch_page("pages/results.py")


