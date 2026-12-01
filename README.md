# AI Career Intelligence & Adaptive Learning Platform

An AI-powered career intelligence platform that analyzes resumes against job descriptions, identifies skill gaps, evaluates job readiness, and generates personalized learning roadmaps to help candidates improve their employability.

## 🚀 Project Overview

The **AI Career Intelligence & Adaptive Learning Platform** aims to bridge the gap between a candidate's existing skills and the skills demanded by the job market.

The platform analyzes a candidate's resume, compares their skills with job requirements, identifies missing skills, estimates proficiency levels, calculates a job-readiness score, and recommends a structured learning path.

## 🎯 Objectives

- Automate resume skill extraction.
- Analyze job descriptions to identify required skills.
- Identify matched, missing, and additional skills.
- Calculate candidate-job skill match percentage.
- Predict skill proficiency levels.
- Calculate an overall job-readiness score.
- Recommend skills based on identified skill gaps.
- Generate personalized learning roadmaps.
- Track learning progress.
- Provide REST APIs for future frontend integration.

## ✨ Features Implemented

### 1. Resume PDF Extraction
Extract text from PDF resumes using Python PDF processing tools.

### 2. Skill Extraction
Identify technical and professional skills using a dictionary-based NLP approach with regular expressions and alias matching.

### 3. Job Description Analysis
Extract relevant skills and requirements from job descriptions.

### 4. Skill Gap Analysis
Compare resume skills against job requirements and identify:

- Matched skills
- Missing skills
- Additional skills
- Skill match percentage

### 5. Skill Proficiency Prediction
Predict skill proficiency levels:

- Beginner
- Intermediate
- Advanced

Using a Machine Learning classification model.

### 6. Job Readiness Scoring
Calculate a candidate's job-readiness score using skill match and estimated proficiency.

### 7. Skill Recommendations
Recommend missing skills with priority levels to help candidates focus on the most important areas.

### 8. Personalized Learning Path Generation
Generate structured learning roadmaps with ordered topics and practical projects for recommended skills.

### 9. Learning Progress Tracking
Track completed topics, remaining topics, skill-level progress, and overall learning progress.

### 10. REST API
Built using FastAPI.

Available endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/health` | API health check |
| GET | `/analyze-candidate` | Analyze a sample resume against a predefined job description |
| POST | `/upload-resume` | Upload a PDF resume and job description for analysis |

Interactive API documentation is available through Swagger UI.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| NLP | Regex-based skill extraction |
| PDF Processing | pdfplumber |
| Backend | FastAPI |
| API Server | Uvicorn |
| Database | SQLite |
| ORM | SQLAlchemy |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
AI-Career-Intelligence-Platform/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── crud.py
│
├── datasets/
│   ├── sample_resumes.csv
│   ├── skill_proficiency.csv
│   └── sample resume PDFs
│
├── ml/
│   ├── skill_extractor.py
│   ├── pdf_extractor.py
│   ├── job_description_analyzer.py
│   ├── skill_gap_analyzer.py
│   ├── proficiency_predictor.py
│   ├── resume_job_analyzer.py
│   ├── candidate_skill_analyzer.py
│   ├── job_readiness_scorer.py
│   ├── skill_recommender.py
│   ├── learning_path_generator.py
│   └── learning_progress_tracker.py
│
├── tests/
│   └── test_skill_extractor.py
│
├── frontend/
├── notebooks/
├── models/
├── docs/
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ayushikor/AI-Career-Intelligence-Platform.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Career-Intelligence-Platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install pandas numpy scikit-learn pdfplumber fastapi uvicorn python-multipart sqlalchemy
```

### 6. Run the Backend Server

```bash
uvicorn backend.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### 7. Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to test the API endpoints, including resume uploads.

## 📊 Example Analysis

Example candidate analysis:

| Metric | Result |
|---|---:|
| Resume skills identified | 6 |
| Job-required skills | 11 |
| Matched skills | 6 |
| Missing skills | 5 |
| Skill match percentage | 54.55% |
| Job readiness score | 59.4/100 |

Example matched skills:

- Python
- SQL
- Machine Learning
- Data Analysis
- Pandas
- NumPy

Example missing skills:

- Excel
- Power BI
- Statistics
- Tableau
- Data Visualization

Example learning recommendations:

- Excel — High Priority
- Power BI — High Priority
- Statistics — High Priority
- Data Visualization — Medium Priority
- Tableau — Medium Priority

## 🧪 Testing

Run the skill extractor evaluation:

```bash
python -m tests.test_skill_extractor
```

Run individual modules:

```bash
python -m ml.skill_extractor
python -m ml.pdf_extractor
python -m ml.job_description_analyzer
python -m ml.skill_gap_analyzer
python -m ml.proficiency_predictor
python -m ml.job_readiness_scorer
python -m ml.skill_recommender
python -m ml.learning_path_generator
python -m ml.learning_progress_tracker
python -m ml.candidate_skill_analyzer
```

## 🗺️ Development Roadmap

- [x] Resume PDF extraction
- [x] Skill extraction
- [x] Job description skill analysis
- [x] Skill gap analysis
- [x] Proficiency prediction prototype
- [x] Job readiness scoring
- [x] Skill recommendation engine
- [x] Learning path generation
- [x] Learning progress tracking
- [x] FastAPI backend
- [x] Resume upload API
- [x] SQLite database configuration
- [x] Candidate database model
- [x] Candidate CRUD functions
- [ ] Integrate database persistence into API endpoints
- [ ] Candidate retrieval API
- [ ] Candidate-specific analysis history
- [ ] Frontend development using React
- [ ] Interactive analytics dashboard
- [ ] Persistent learning progress
- [ ] Advanced NLP-based skill extraction
- [ ] Improved proficiency prediction using real-world datasets
- [ ] Docker deployment

## ⚠️ Current Limitations

- Skill extraction currently uses a predefined skill dictionary and regex matching.
- Proficiency prediction uses a small synthetic dataset and placeholder candidate inputs.
- Learning paths are currently predefined templates.
- Skill recommendation priorities are manually configured.
- Job-readiness scoring weights are prototype values and have not been validated on real-world hiring data.
- Database configuration and candidate CRUD functions have been created; API persistence integration is still in progress.
- The frontend is under development.

## 🔮 Future Enhancements

- Semantic skill extraction using NLP and transformer models.
- Real-time job market skill demand analysis.
- Integration with external job platforms.
- AI-powered adaptive learning recommendations.
- Candidate profiles and authentication.
- Interactive learning analytics dashboard.
- Persistent learning history.
- Cloud deployment and scalability.

## 👩‍💻 Author

**Ayushi**

GitHub: [Ayushikor](https://github.com/Ayushikor)

## 📄 License

This project is currently developed for educational and portfolio purposes.
