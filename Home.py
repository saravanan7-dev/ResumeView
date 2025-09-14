import streamlit as st
import PyPDF2, io
from services.AnalysisModel import start_resume_review_chat

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📃",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.title("AI Resume Analyzer")
st.markdown("Upload your resume and get AI-powered feedback tailored to your needs!")

if "resume" not in st.session_state:
    st.session_state.resume = None
if "role" not in st.session_state:
    st.session_state.role = None
if "allow_mock" not in st.session_state:
    st.session_state.allow_mock = False
    

uploaded_file = st.file_uploader("Upload your resume (PDF or TXT)", type=["pdf","word","txt"])
job_role = st.text_input("Enter the job role you're targeting")
analyze = st.button("Analyze Resume")

def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    else:
        return uploaded_file.read().decode("utf-8")


if analyze:

    if not uploaded_file:
            st.error("⚠️ Please upload a resume file before analyzing.")
            st.stop()

    if not job_role.strip():
        st.error("⚠️ Please enter the job role before analyzing your resume.")
        st.stop()
    
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("⚠️ File doesn't contain any content.")
            st.stop()

        st.session_state.resume = file_content.strip()
        st.session_state.role = job_role.strip()

        prompt = f"""
        You are an expert resume reviewer. Please analyze this resume and provide structured, actionable feedback:

        1. Content clarity and impact  
        2. Skills presentation  
        3. Experience descriptions  
        4. Improvements for the role {job_role}  

        Resume:
        {file_content}
        """

        with st.spinner("AI is analyzing..."):
            chat_session = start_resume_review_chat()
            response = chat_session.send_message(prompt)
        st.markdown("### Analysis Results")
        st.markdown(response.text)
        st.session_state.allow_mock = True

    except Exception as e:
        st.error(f"An error occurred: {e}")


if st.button("Enter mock interview", disabled = not st.session_state.allow_mock):
    st.switch_page("pages/Mock Interview.py")