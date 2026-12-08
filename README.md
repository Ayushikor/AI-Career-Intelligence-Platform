# AI Career Intelligence & Adaptive Learning Platform

An AI-powered career development platform that analyzes resumes, identifies skill gaps, evaluates job readiness, recommends relevant skills, generates personalized learning paths, tracks learning progress, and provides AI-assisted interview preparation.

## 🚀 Project Status

**Functional Prototype — Core Features Implemented**

The platform includes resume analysis, career intelligence, adaptive learning, interview preparation, user authentication, and an interactive dashboard.

Core API functionality is covered by an automated test suite with **15 passing tests**. Further real-world ML validation, security hardening, and deployment work remain.

## ✨ Features

### 1. Resume Analysis
- Upload PDF resumes.
- Extract resume text using pdfplumber.
- Identify technical skills using dictionary- and regex-based matching.
- Analyze candidate skills against job requirements.

### 2. Job Description Analysis
- Extract required skills from job descriptions.
- Compare candidate skills with job requirements.
- Identify matched, missing, and additional skills.
- Calculate skill-match percentages.

### 3. Career Intelligence
- Predict skill proficiency using Scikit-learn.
- Calculate job-readiness scores.
- Recommend skills based on identified skill gaps.
- Provide candidate-level career insights.

### 4. Adaptive Learning
- Generate personalized learning paths.
- Organize learning resources into skill-specific topics.
- Track completed and remaining topics.
- Calculate skill-level and overall learning progress.
- Persist learning progress using SQLite.

### 5. AI Interview Preparation
- Generate interview questions based on candidate skill gaps.
- Evaluate candidate answers using Ollama and Llama 3.2.
- Provide scores, feedback, strengths, improvement suggestions, and sample answers.

### 6. User Authentication and Security
- User registration and login.
- Password hashing.
- JWT-based authentication.
- Protected API endpoints.
- User-specific resume analysis and learning-progress access.

### 7. Interactive Dashboard
- React-based user interface.
- Registration and login screens.
- Resume upload and analysis.
- Skill-gap and job-readiness results.
- Interactive learning progress tracking.
- Interview preparation and answer evaluation.

## 🛠️ Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python, JavaScript |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| NLP | Regex-based skill extraction |
| PDF Processing | pdfplumber |
| AI Model | Ollama, Llama 3.2 |
| Backend | FastAPI, Pydantic |
| Authentication | JWT, Passlib, bcrypt |
| Database | SQLite, SQLAlchemy |
| Frontend | React, Vite |
| Styling | Tailwind CSS, CSS |
| Testing | Pytest, FastAPI TestClient |
| Version Control | Git, GitHub |

## 📁 Project Structure

```text
AI-Career-Intelligence-Platform/
├── backend/
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   └── models.py
├── datasets/
├── docs/
│   └── PROJECT_REVIEW.md
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── Auth.jsx
│   │   └── Auth.css
│   └── package.json
├── ml/
├── models/
├── notebooks/
├── tests/
│   ├── test_api.py
│   └── test_skill_extractor.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Git
- Ollama

### 1. Clone the repository

```powershell
git clone https://github.com/Ayushikor/AI-Career-Intelligence-Platform.git
cd AI-Career-Intelligence-Platform
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
pip install -r requirements.txt
```

### 4. Set up the AI model

Install Ollama and download the model:

```powershell
ollama pull llama3.2:3b
```

Make sure Ollama is running before using interview-answer evaluation.

### 5. Start the backend

From the project root:

```powershell
python -m uvicorn backend.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite, usually:

http://localhost:5173/

## 🔐 Authentication

The platform supports:

- User registration through `/register`.
- User login through `/login`.
- JWT access tokens.
- Authenticated profile access through `/profile`.
- Protected resume upload, analysis, learning-progress, and interview-question endpoints.

Authenticated requests use the following header:

```text
Authorization: Bearer <access_token>
```

## 🧪 Testing

Run the automated API test suite:

```powershell
python -m pytest -v
```

Run the skill extraction evaluation:

```powershell
python -m tests.test_skill_extractor
```

The API test suite currently has **15 passing tests**, covering core API functionality, resume upload validation, learning progress, and interview-answer evaluation.

## 📊 Current Limitations

- Some ML components use small synthetic datasets and require real-world validation.
- Proficiency prediction is a prototype trained on limited synthetic data.
- Some proficiency prediction inputs are placeholders.
- Job-readiness scoring uses prototype weighting.
- Skill extraction relies primarily on predefined dictionaries and regex patterns.
- Interview evaluation requires broader consistency testing.
- Production security hardening and deployment are still required.

## 🔮 Future Enhancements

- Test user data isolation across multiple accounts.
- Expand and validate ML models using representative datasets.
- Improve skill extraction using advanced NLP techniques.
- Integrate real learning resources and external courses.
- Expand automated testing and security validation.
- Add Docker-based deployment.
- Explore production-ready database infrastructure.
- Improve dashboard analytics and career recommendations.

## 📚 Documentation

See [Project Review](docs/PROJECT_REVIEW.md) for implementation details, project status, and remaining development work.

## ⚠️ Disclaimer

This project is an educational functional prototype. Machine learning predictions and AI-generated interview feedback should not be treated as definitive career or hiring decisions.

## 👩‍💻 Author

**Ayushi**

GitHub: https://github.com/Ayushikor/AI-Career-Intelligence-Platform