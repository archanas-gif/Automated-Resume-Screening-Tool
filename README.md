# Automated Resume Screening Tool

## Project Overview

The Automated Resume Screening Tool is an AI/NLP-based application that helps recruiters automatically analyze resumes and compare them with job descriptions.

This project simulates how modern ATS (Applicant Tracking Systems) work in real companies by:
- extracting resume text
- analyzing candidate skills
- comparing resumes with job requirements
- calculating matching scores
- ranking candidates automatically

The system supports:
- PDF resumes
- DOCX resumes
- TXT resumes

A professional Streamlit dashboard is included for interactive resume screening and visualization.

---

# Features

- Resume Upload Dashboard
- PDF Resume Parsing
- DOCX Resume Parsing
- TXT Resume Parsing
- Job Description Matching
- NLP-Based Text Processing
- TF-IDF Vectorization
- Cosine Similarity Scoring
- Candidate Ranking
- Shortlisting System
- CSV Report Generation
- Interactive Streamlit Dashboard
- Resume Score Visualization

---

# Industry Relevance

Modern companies receive thousands of resumes for a single job opening.

This project demonstrates how ATS systems:
- scan resumes
- extract keywords
- compare skills
- rank candidates
- shortlist applicants automatically

This project is useful for:
- Python Developer roles
- NLP projects
- HR Tech systems
- Automation projects
- AI/ML portfolios

---

# Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Streamlit | Dashboard UI |
| Pandas | Data Handling |
| NumPy | Numerical Operations |
| Scikit-learn | TF-IDF & Similarity |
| PyPDF2 | PDF Extraction |
| python-docx | DOCX Extraction |
| Matplotlib | Data Visualization |

---

# Project Structure

Automated-Resume-Screening-Tool/
│
├── data/
│   └── job_description.txt
│
├── images/
│   ├── screenshot1.png
│   ├── screenshot2.png
│   ├── screenshot3.png
│   ├── screenshot4.png
│   └── screenshot5.png
│
├── outputs/
│   └── ranking_report.csv
│
├── resumes/
│   ├── software engineer.pdf
│   ├── data analyst.pdf.pdf
│   └── resume1.txt
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt

# Installation

## Clone Repository

git clone https://github.com/archanas-gif/Automated-Resume-Screening-Tool


---

## Open Project Folder


cd Automated-Resume-Screening-Tool


---

## Create Virtual Environment

### Windows

python -m venv venv
venv\Scripts\activate

---

## Install Required Libraries


pip install -r requirements.txt

---

# Run Project


streamlit run main.py


---

# Dashboard Features

The dashboard allows users to:
- upload resumes
- upload job descriptions
- analyze resumes automatically
- view candidate ranking
- view shortlisted/rejected candidates
- download CSV reports
- visualize scores using charts

---

# Resume Screening Workflow

Resume Upload
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Resume Ranking
      ↓
Shortlist Decision
      ↓
CSV Report Generation


---

# NLP & Machine Learning Concepts Used

## TF-IDF Vectorization

TF-IDF converts resume and job description text into numerical vectors based on keyword importance.

---

## Cosine Similarity

Cosine similarity measures similarity between:
- resume content
- job description

Higher similarity score indicates a better candidate match.

---

# Screenshots

Added screenshots inside the `images/` folder.

Recommended screenshots:
- dashboard UI
- upload section
- ranking table
- resume score chart

---

# Learning Outcomes

Through this project, I learned:
- NLP basics
- resume parsing
- TF-IDF vectorization
- cosine similarity
- Streamlit dashboard development
- data processing
- automation workflow
- ATS simulation
- GitHub project structuring

---

# Future Improvements

Possible future enhancements:
- Named Entity Recognition (NER)
- AI-based skill extraction
- FastAPI backend
- recruiter authentication
- database integration
- AI resume recommendations
- Next.js frontend

---

# Author
Archana