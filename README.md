# 📄 Automated Resume Screening Tool

An industry-oriented ATS (Applicant Tracking System) simulation built with Python and Streamlit. This tool uses Natural Language Processing (NLP) to rank resumes against job descriptions.

## 🚀 Features
- **File Support:** Extracts text from PDF and DOCX formats.
- **NLP Engine:** Uses TF-IDF Vectorization and Cosine Similarity for ranking.
- **Dashboard:** Interactive UI for HR teams to upload resumes and view rankings.
- **Reporting:** Export shortlisted candidates to a CSV report.

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **Data Handling:** Pandas, NumPy
- **NLP:** Scikit-learn (TfidfVectorizer)
- **Parsing:** PyPDF2, python-docx

## 📊 How it Works
1. User uploads multiple resumes and pastes a Job Description.
2. The system cleans the text (removing stop words and special characters).
3. TF-IDF converts text into numerical vectors.
4. Cosine Similarity calculates the match percentage between the JD and each resume.
5. Candidates are ranked and categorized as "Shortlisted" or "Rejected."

## 📸 Sample Output
[Insert your result table screenshot here]