import streamlit as st
from src.extractor import get_pdf_text, get_docx_text
from src.processor import calculate_scores
from src.reporter import generate_report

st.set_page_config(page_title="AI Resume Screener", page_icon="📄")
st.title("ATS - Automated Resume Screening Tool")

# Sidebar for Job Description
st.sidebar.header("Job Settings")
jd_text = st.sidebar.text_area("Paste the Job Description (JD):", height=300)

# Main Area for File Uploads
st.subheader("Upload Resumes")
uploaded_files = st.file_uploader("Upload PDF or DOCX files", type=["pdf", "docx"], accept_multiple_files=True)

if st.button("Run Screening"):
    if not jd_text:
        st.warning("Please paste a Job Description first!")
    elif not uploaded_files:
        st.warning("Please upload at least one resume!")
    else:
        with st.spinner("Analyzing resumes..."):
            resume_contents = []
            filenames = []

            for file in uploaded_files:
                if file.name.endswith(".pdf"):
                    content = get_pdf_text(file)
                else:
                    content = get_docx_text(file)
                
                resume_contents.append(content)
                filenames.append(file.name)

            # Process and Rank
            scores = calculate_scores(jd_text, resume_contents)
            results_df = generate_report(filenames, scores)

            # Display Results
            st.success("Screening Complete!")
            st.dataframe(results_df, use_container_width=True)

            # Download Option
            csv = results_df.to_csv(index=False).encode('utf-8')
            st.download_button("Download Selection Report", csv, "Shortlist.csv", "text/csv")