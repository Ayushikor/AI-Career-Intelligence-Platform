
# AI Career Intelligence & Adaptive Learning Platform

An AI-powered career development platform that analyzes resumes, identifies skill gaps, evaluates job readiness, recommends skills, generates personalized learning paths, tracks learning progress, and provides AI-assisted interview preparation.

## 🚀 Project Status

**Estimated completion: 80% — Functional Prototype**

Core workflows have been implemented and tested. Further ML validation, security improvements, automated testing, and deployment work remain.

## ✨ Features

### 1. Resume Analysis
- Upload PDF resumes.
- Extract resume text.
- Identify technical skills.

### 2. Job Description Analysis
- Extract required skills from job descriptions.
- Compare candidate skills with job requirements.
- Identify matched, missing, and additional skills.

### 3. Career Intelligence
- Predict skill proficiency using machine learning.
- Calculate job-readiness scores.
- Recommend skills based on identified gaps.

### 4. Adaptive Learning
- Generate personalized learning paths.
- Track completed and remaining topics.
- Calculate skill-level and overall progress.
- Persist learning progress in SQLite.

### 5. AI Interview Preparation
- Generate interview questions based on skill gaps.
- Evaluate candidate answers using Ollama and Llama 3.2.
- Provide scores, feedback, strengths, improvements, and suggested answers.

### 6. Interactive Dashboard
- React-based frontend.
- Resume upload and analysis.
- Skill-gap and job-readiness results.
- Interactive learning progress.
- Interview preparation and evaluation.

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
| Database | SQLite, SQLAlchemy |
| Frontend | React, Vite |
| Styling | Tailwind CSS, CSS |
| Version Control | Git, GitHub |

## 📁 Project Structure

```text
AI-Career-Intelligence-Platform/
├── backend/
├── datasets/
├── docs/
│   └── PROJECT_REVIEW.md
├── frontend/
├── ml/
├── models/
├── notebooks/
├── tests/
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites
- Python
- Node.js and npm
- Git
- Ollama

### 1. Clone the repository

```bash
git clone https://github.com/Ayushikor/AI-Career-Intelligence-Platform.git
cd AI-Career-Intelligence-Platform
```

### 2. Create a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
pip install -r requirements.txt
```

### 4. Set up the AI model

Install Ollama, then run:

```powershell
ollama pull llama3.2:3b
```

Make sure Ollama is running before using interview-answer evaluation.

### 5. Start the backend

From the project root:

```powershell
python -m uvicorn backend.main:app --reload
```

Backend: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite, usually:

http://localhost:5173/

## 🧪 Testing

Run the skill extraction evaluation:

```powershell
python -m tests.test_skill_extractor
```

Use the Swagger documentation to test the backend API endpoints.

## 📊 Current Limitations

- Some ML components use small synthetic datasets and require real-world validation.
- Some proficiency prediction inputs are placeholders.
- Job-readiness scoring uses prototype weights.
- Interview evaluation requires broader consistency testing.
- Authentication, production security, and deployment are still pending.

## 🔮 Future Enhancements

- User registration and authentication.
- Larger and more representative ML datasets.
- Improved model training and validation.
- Integration with real learning resources.
- Expanded automated testing.
- Docker-based deployment.
- Production database and security improvements.

## 📚 Documentation

See [Project Review](docs/PROJECT_REVIEW.md) for the implementation status and remaining development work.

## ⚠️ Disclaimer

This project is an educational functional prototype. Machine learning predictions and AI-generated interview feedback should not be treated as definitive career or hiring decisions.

## 👩‍💻 Author

**Ayushi**

GitHub: https://github.com/Ayushikor/AI-Career-Intelligence-Platform
