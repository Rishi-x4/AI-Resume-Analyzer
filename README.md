
# 🤎 AI Resume Analyzer

### Intelligent Resume Screening & Job Matching System

An AI-powered web application that analyzes resumes against job descriptions, identifies matching and missing skills, and provides actionable suggestions to improve a candidate's chances of getting shortlisted.

## ✨ Features

- 📄 PDF Resume Upload
- 🤖 Automated Resume Analysis
- 🎯 Skill Matching Score
- 🔍 Missing Skill Detection
- 📊 Resume and Job Description Similarity
- 💡 AI-Based Improvement Suggestions
- 📥 Downloadable Analysis Report
- 🎨 Premium Brown & Black Dashboard
- 📱 Responsive Interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| spaCy | Natural Language Processing |
| Scikit-learn | Machine Learning |
| TF-IDF | Text vectorization |
| Cosine Similarity | Text similarity calculation |
| PyMuPDF | PDF text extraction |

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── resume_parser.py
├── matcher.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample_job_description.txt
│
└── utils/
    └── report_generator.py
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd AI-Resume-Analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the spaCy language model

```bash
python -m spacy download en_core_web_sm
```

### 7. Run the application

```bash
streamlit run app.py
```

The application will open at:

http://localhost:8501

## 🧠 How It Works

1. Upload a resume in PDF format.
2. Enter the target job description.
3. Extract text from the uploaded resume.
4. Identify skills in the resume and job description.
5. Calculate the skill matching percentage.
6. Calculate text similarity using TF-IDF and Cosine Similarity.
7. Display matched and missing skills.
8. Generate improvement suggestions.
9. Download the analysis report.

## 🚀 Future Improvements

- Integration with Large Language Models (LLMs).
- Generative AI-based resume improvement.
- ATS-friendly resume evaluation.
- Multiple resume format support.
- Advanced job recommendation system.

## 👩‍💻 Project Information

**Project Name:** AI Resume Analyzer

**Domain:** Artificial Intelligence & Machine Learning

**Category:** NLP and Machine Learning

## ⭐ Acknowledgements

Built using Python, Streamlit, Natural Language Processing, and Machine Learning.

---

**If you find this project useful, consider giving it a star! ⭐**
Live - https://ai-resume-analyzer-o5sidfl8y8a7uq6yxcsyky.streamlit.app/
