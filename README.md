# AI-Recruitment-System
AI Powered Candidate Ranking System
# 🤖 TalentMatch AI - Intelligent Candidate Ranking System

## 📌 Overview

TalentMatch AI is an AI-powered recruitment system developed for the Hack2Skill Hackathon. The application ranks candidates by analyzing multiple profile attributes such as skills, experience, current role, recruiter signals, GitHub activity, interview completion rate, and profile completeness instead of relying only on keyword matching.

---

## 🚀 Features

- 📄 Paste a Job Description
- 🧠 AI-inspired Candidate Ranking
- ✅ Skill Matching
- 💼 Experience Evaluation
- 👨‍💻 GitHub Activity Scoring
- 📊 Recruiter Signal Analysis
- 🏆 Top 20 Candidate Recommendations
- 📥 Export Ranked Candidates

---

## 🛠 Tech Stack

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- JSONL Dataset

---

## 📂 Project Structure

```
AI-Recruitment-System/
│
├── backend/
│   ├── api/
│   ├── services/
│   └── main.py
│
├── data/
│   └── candidates.jsonl
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── outputs/
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
uvicorn backend.main:app --reload
```

Open your browser

```
http://127.0.0.1:8000
```

---

## 🧠 Ranking Logic

The candidate score is calculated using multiple factors:

- Skill Match
- Years of Experience
- Current Role Match
- Open to Work Status
- GitHub Activity
- Interview Completion Rate
- Recruiter Response Rate
- Profile Completeness
- Career History Analysis

The final score is normalized to **100**.

---

## 📊 Output

The system displays the Top 20 ranked candidates and allows exporting the ranked results.

---

## 🔮 Future Improvements

- Semantic Search using Sentence Transformers
- LLM-based Candidate Ranking
- Resume Parsing
- Vector Database Integration
- Explainable AI Recommendations

---

## 👥 Team

Developed for the **Hack2Skill AI Recruitment Challenge**.
