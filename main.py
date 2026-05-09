import streamlit as st
import pandas as pd
import re
from PyPDF2 import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt

# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Automated Resume Screening Dashboard",
    layout="wide"
)

# =========================================
# TITLE
# =========================================

st.title("📄 Automated Resume Screening Dashboard")

st.markdown(
    "AI-powered Resume Screening using NLP & Machine Learning"
)

# =========================================
# SIDEBAR
# =========================================

st.sidebar.header("Upload Files")

uploaded_resumes = st.sidebar.file_uploader(
    "Upload Resume Files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

uploaded_jd = st.sidebar.file_uploader(
    "Upload Job Description",
    type=["txt"]
)

analyze_button = st.sidebar.button("Analyze Resumes")

# =========================================
# TEXT CLEANING FUNCTION
# =========================================

def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9 ]', '', text)

    text = re.sub(r'\s+', ' ', text)

    return text

# =========================================
# PDF TEXT EXTRACTION
# =========================================

def extract_pdf(file):

    text = ""

    try:

        reader = PdfReader(file)

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    except Exception as e:

        st.error(f"Error reading PDF: {e}")

    return text

# =========================================
# DOCX TEXT EXTRACTION
# =========================================

def extract_docx(file):

    text = ""

    try:

        doc = Document(file)

        for para in doc.paragraphs:
            text += para.text + "\n"

    except Exception as e:

        st.error(f"Error reading DOCX: {e}")

    return text

# =========================================
# TXT TEXT EXTRACTION
# =========================================

def extract_txt(file):

    try:

        return file.read().decode("utf-8")

    except Exception as e:

        st.error(f"Error reading TXT file: {e}")

        return ""

# =========================================
# MAIN ANALYSIS
# =========================================

if analyze_button:

    # =====================================
    # CHECK JOB DESCRIPTION
    # =====================================

    if uploaded_jd is None:

        st.error("Please upload a Job Description file.")

    # =====================================
    # CHECK RESUMES
    # =====================================

    elif not uploaded_resumes:

        st.error("Please upload at least one resume.")

    else:

        # =================================
        # READ JOB DESCRIPTION
        # =================================

        jd_text = uploaded_jd.read().decode("utf-8")

        jd_text = clean_text(jd_text)

        # =================================
        # STORE RESUME DATA
        # =================================

        resume_texts = []

        resume_names = []

        # =================================
        # PROCESS RESUMES
        # =================================

        for file in uploaded_resumes:

            text = ""

            # PDF
            if file.name.endswith(".pdf"):

                text = extract_pdf(file)

            # DOCX
            elif file.name.endswith(".docx"):

                text = extract_docx(file)

            # TXT
            elif file.name.endswith(".txt"):

                text = extract_txt(file)

            # CLEAN TEXT
            text = clean_text(text)

            # SAVE ONLY NON-EMPTY RESUMES
            if text.strip() != "":

                resume_texts.append(text)

                resume_names.append(file.name)

        # =================================
        # CHECK EMPTY RESUMES
        # =================================

        if len(resume_texts) == 0:

            st.error("No readable resumes found!")

        else:

            # =============================
            # TF-IDF VECTORIZATION
            # =============================

            documents = [jd_text] + resume_texts

            vectorizer = TfidfVectorizer()

            tfidf_matrix = vectorizer.fit_transform(documents)

            # =============================
            # COSINE SIMILARITY
            # =============================

            job_vector = tfidf_matrix[0]

            resume_vectors = tfidf_matrix[1:]

            scores = cosine_similarity(
                job_vector,
                resume_vectors
            )

            # =============================
            # RESULTS
            # =============================

            results = []

            shortlisted = 0

            rejected = 0

            for i in range(len(resume_names)):

                score = round(scores[0][i] * 100, 2)

                # =========================
                # STATUS LOGIC
                # =========================

                if score >= 60:

                    status = "Highly Recommended"

                    shortlisted += 1

                elif score >= 25:

                    status = "Shortlisted"

                    shortlisted += 1

                else:

                    status = "Rejected"

                    rejected += 1

                results.append({

                    "Resume": resume_names[i],

                    "Score": score,

                    "Status": status
                })

            # =============================
            # CREATE DATAFRAME
            # =============================

            df = pd.DataFrame(results)

            df = df.sort_values(
                by="Score",
                ascending=False
            )

            # =============================
            # METRICS
            # =============================

            st.divider()

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Resumes",
                len(df)
            )

            col2.metric(
                "Shortlisted",
                shortlisted
            )

            col3.metric(
                "Rejected",
                rejected
            )

            st.divider()

            # =============================
            # SHOW TABLE
            # =============================

            st.subheader("📊 Resume Ranking Results")

            st.dataframe(
                df,
                use_container_width=True
            )

            # =============================
            # SHOW CHART
            # =============================

            st.subheader("📈 Resume Scores")

            fig, ax = plt.subplots(figsize=(10, 5))

            ax.bar(
                df["Resume"],
                df["Score"]
            )

            ax.set_xlabel("Resume")

            ax.set_ylabel("Score")

            ax.set_title("Resume Matching Scores")

            plt.xticks(rotation=15)

            st.pyplot(fig)

            # =============================
            # TOP CANDIDATE
            # =============================

            st.subheader("🏆 Top Candidate")

            top_candidate = df.iloc[0]

            st.success(
                f"{top_candidate['Resume']} scored "
                f"{top_candidate['Score']}%"
            )

            # =============================
            # DOWNLOAD CSV
            # =============================

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(

                label="📥 Download CSV Report",

                data=csv,

                file_name="ranking_report.csv",

                mime="text/csv"
            )

            # =============================
            # SAVE CSV TO OUTPUTS FOLDER
            # =============================

            try:

                import os

                os.makedirs("outputs", exist_ok=True)

                df.to_csv(
                    "outputs/ranking_report.csv",
                    index=False
                )

                st.success(
                    "CSV Report Saved Successfully "
                    "in outputs folder."
                )

            except Exception as e:

                st.error(f"Error saving CSV: {e}")