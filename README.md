# 🤖 InterviewIQ-AI

An AI-powered Mock Interview Platform that helps students and job seekers prepare for technical interviews by providing role-based interview questions, AI-based answer evaluation, and detailed performance reports.

---

## 📌 Project Overview

InterviewIQ-AI simulates a real technical interview environment. Candidates can select their desired job role, answer randomly generated interview questions, receive AI-based feedback using Natural Language Processing (NLP), and view a comprehensive performance report at the end of the interview.

This project was developed as a Final Year Engineering Project.

---

# ✨ Features

- 👤 Candidate Registration
- 🎯 Role-Based Interview Selection
- 📚 Random Question Generation
- 🤖 AI Answer Evaluation using Sentence Transformers
- 📊 Similarity Score Calculation
- 💬 Instant Feedback
- 📈 Topic-wise Performance Analysis
- 🏆 Overall Recommendation
- 📄 Final Interview Report
- 🗄 SQLite Database Integration
- 📱 Responsive Frontend
- 📖 Swagger API Documentation

---

# 🖼 Project Screens

- 🏠 Landing Page
- ⚙ Interview Setup
- ❓ Interview Questions
- 🤖 AI Evaluation
- 📊 Final Dashboard
- 📖 Swagger Documentation

---

# 🏗 System Architecture

```
                +----------------+
                |    Frontend    |
                | HTML CSS JS    |
                +-------+--------+
                        |
                        |
                  REST API
                        |
                        v
                +----------------+
                |    FastAPI     |
                |    Backend     |
                +-------+--------+
                        |
       +----------------+----------------+
       |                                 |
       |                                 |
+--------------+                 +----------------+
| AI Evaluation|                 | SQLite Database|
| Sentence     |                 | Interviews     |
| Transformer  |                 | Answers        |
+--------------+                 +----------------+
```

---

# 🛠 Technology Stack

## Frontend

- HTML5
- CSS3
- JavaScript
- Chart.js

## Backend

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic

## AI / NLP

- Sentence Transformers
- all-MiniLM-L6-v2
- PyTorch

## Database

- SQLite

---

# 📂 Project Structure

```
InterviewIQ-AI
│
├── backend
│   ├── ai
│   ├── database.py
│   ├── routers
│   ├── services
│   ├── models
│   ├── schemas
│   ├── utils
│   ├── config.py
│   └── main.py
│
├── frontend
│   ├── css
│   ├── js
│   ├── images
│   ├── index.html
│   ├── setup.html
│   ├── interview.html
│   ├── result.html
│   └── final.html
│
├── dataset
│   ├── python_developer.json
│   ├── java_developer.json
│   ├── ai_engineer.json
│   ├── data_analyst.json
│   ├── fullstack_developer.json
│   └── hr_interview.json
│
├── requirements.txt
├── README.md
└── interviewiq.db
```

---

# ⚙ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/InterviewIQ-AI.git

cd InterviewIQ-AI
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Run Backend

```bash
uvicorn backend.main:app --reload
```

Backend runs on

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## Run Frontend

Open

```
frontend/index.html
```

or run with VS Code Live Server.

---

# 🔌 API Endpoints

## Start Interview

```
POST /interview/start
```

---

## Submit Answer

```
POST /evaluation/submit
```

---

## Final Report

```
POST /report/final
```

---

# 🧠 AI Evaluation Workflow

1. Candidate submits answer.
2. Text preprocessing removes unnecessary characters.
3. Sentence Transformer converts answers into embeddings.
4. Cosine similarity is calculated.
5. Similarity score is converted into percentage.
6. AI feedback is generated.
7. Result is stored in SQLite.
8. Final report is generated.

---

# 📊 Evaluation Criteria

| Score | Recommendation |
|---------|---------------|
| 90 – 100 | Excellent |
| 80 – 89 | Very Good |
| 70 – 79 | Good |
| 60 – 69 | Average |
| 40 – 59 | Needs Improvement |
| Below 40 | Beginner |

---

# 🎯 Supported Roles

- Python Developer
- Java Developer
- AI Engineer
- Data Analyst
- Full Stack Developer
- HR Interview

---

# 📈 Future Enhancements

- Resume Upload
- Voice-based Interview
- Speech-to-Text
- Text-to-Speech
- Emotion Detection
- Eye Contact Analysis
- Admin Dashboard
- Online Database Support
- User Authentication
- Cloud Deployment

---

# 👨‍💻 Author

**Akshaya Peddapatla**

Department of Computer Science and Engineering (Data Science)

Vardhaman College of Engineering

Hyderabad, India

---

# 📜 License

This project was developed for educational and academic purposes.

---

# ⭐ Acknowledgements

- FastAPI
- Sentence Transformers
- Hugging Face
- SQLAlchemy
- PyTorch
- Chart.js

---

## ⭐ If you like this project, don't forget to give it a star on GitHub!