# 🎯 AI-Powered Job & Skill Gap Analyzer

An AI-powered web application that analyzes resumes, compares candidate skills with job descriptions, identifies missing skills, and provides personalized learning recommendations.

**Live Demo:** https://mahitha901-ai-job-skill-gap-analyzer-app-9xj66k.streamlit.app/

**GitHub Repository:** https://github.com/mahitha901/AI-Job-Skill-Gap-Analyzer

---

## 📌 Project Overview

Job seekers often find it difficult to understand whether their resumes match the technical requirements of a job.

The AI-Powered Job & Skill Gap Analyzer helps solve this problem by extracting technical skills from resumes and comparing them with job descriptions.

The application identifies matching skills, missing skills, and additional skills. It also calculates text similarity scores and recommends learning resources for missing skills.

## 🎯 Objectives

- Automate technical skill extraction from PDF resumes.
- Compare resume skills with job requirements.
- Identify missing and additional skills.
- Calculate text similarity using NLP techniques.
- Generate personalized learning recommendations.
- Provide an interactive dashboard for resume analysis.

## ✨ Features

1. **Resume Upload:** Upload a resume in PDF format.
2. **Skill Extraction:** Automatically identify technical skills using a predefined skill dictionary.
3. **Job Description Analysis:** Extract required skills from the provided job description.
4. **Skill Gap Analysis:** Identify matching, missing, and additional skills.
5. **Skill Match Score:** Calculate the percentage of required skills found in the resume.
6. **TF-IDF Similarity:** Compare resume and job description text using TF-IDF and cosine similarity.
7. **Semantic Similarity:** Use Sentence-BERT embeddings to calculate semantic similarity.
8. **Learning Recommendations:** Suggest topics, projects, and learning resources for missing skills.
9. **Interactive Dashboard:** Display analysis results through charts and metrics.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyMuPDF | PDF text extraction |
| Scikit-learn | TF-IDF and cosine similarity |
| Sentence-Transformers | Semantic similarity |
| Plotly | Interactive visualizations |
| JSON | Technical skill dictionary |

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[Upload PDF Resume] --> B[Extract Resume Text]
    B --> C[Extract Resume Skills]
    D[Enter Job Description] --> E[Extract Job Skills]
    C --> F[Skill Matching Engine]
    E --> F
    B --> G[TF-IDF Similarity]
    D --> G
    B --> H[Sentence-BERT]
    D --> H
    F --> I[Identify Matching and Missing Skills]
    I --> J[Recommendation Engine]
    G --> K[Analysis Dashboard]
    H --> K
    J --> K
    I --> K
```

## 🔍 How It Works

### 1. Resume Processing
The user uploads a PDF resume. PyMuPDF extracts the text from the document.

### 2. Skill Extraction
The extracted resume text and job description are checked against a predefined technical skill dictionary using Python and regular expressions.

### 3. Skill Matching
The system compares the extracted skill sets using set operations.

- Matching Skills: Skills present in both documents.
- Missing Skills: Skills required by the job but absent from the resume.
- Additional Skills: Skills in the resume that are not listed in the job description.

### 4. Similarity Analysis

**TF-IDF Similarity**

Uses Term Frequency-Inverse Document Frequency to convert text into numerical vectors and cosine similarity to compare the documents.

**Sentence-BERT Similarity**

Uses the pretrained `all-MiniLM-L6-v2` model to generate sentence embeddings and calculate cosine similarity.

### 5. Recommendation Generation

The recommendation engine identifies missing skills and provides:

- Learning priority
- Topics to study
- Suggested projects
- Learning resources

### 6. Dashboard

Streamlit displays the results using metrics, charts, skill lists, and learning recommendations.

## 📊 Skill Match Calculation

The skill match score is calculated using:

\[
\text{Skill Match Score} =
\frac{\text{Matching Skills}}{\text{Total Job Skills}}
\times 100
\]

For example, if 7 out of 10 required skills match:

**Skill Match Score = 70%**

Note: This score measures technical skill coverage. It does not represent the probability of getting hired.

## 📁 Project Structure

```text
AI_Job_Skill_Analyzer/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── data/
│   └── skills.json
│
├── src/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── matching_engine.py
│   ├── recommendation_engine.py
│   ├── text_similarity.py
│   └── semantic_similarity.py
│
├── test_semantic.py
└── test_similarity.py
```

## 🚀 Installation and Setup

### Prerequisites

- Python
- Git
- VS Code (recommended)

### Step 1: Clone the repository

```bash
git clone https://github.com/mahitha901/AI-Job-Skill-Gap-Analyzer.git
```

### Step 2: Navigate to the project folder

```bash
cd AI-Job-Skill-Gap-Analyzer
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

The application was tested with different scenarios:

- Valid resume and job description.
- Missing resume upload.
- Empty job description.
- Job description without recognized technical skills.
- Resume without recognized technical skills.
- Resume containing matching and missing skills.

## ⚠️ Current Limitations

- Skill extraction depends on a predefined dictionary.
- Skills expressed using unfamiliar terms or synonyms may not be detected.
- Image-based or scanned PDFs may not provide readable text without OCR.
- Similarity scores do not guarantee job suitability or hiring success.
- Recommendations are based on predefined rules rather than a dynamically trained recommendation model.

## 🔮 Future Enhancements

- Add OCR support for scanned resumes.
- Expand the skill dictionary with more technical domains.
- Improve synonym and context-based skill extraction.
- Add downloadable PDF analysis reports.
- Support multiple job descriptions.
- Develop a more advanced semantic skill-matching system.
- Introduce user accounts and analysis history.

## 👩‍💻 Author

**Mahitha Bellam**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: https://github.com/mahitha901

---

⭐ If you find this project useful, consider giving the repository a star!
