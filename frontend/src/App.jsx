
import { useEffect, useState } from 'react'
import './App.css'

const API_URL = 'http://127.0.0.1:8000'
const STORAGE_KEY = 'careerPlatformLastCandidate'

function App() {
  const [resume, setResume] = useState(null)
  const [savedResumeName, setSavedResumeName] = useState('')
  const [jobDescription, setJobDescription] = useState('')
  const [analysis, setAnalysis] = useState(null)
  const [interviewQuestions, setInterviewQuestions] = useState([])
  const [loading, setLoading] = useState(false)
  const [restoring, setRestoring] = useState(true)
  const [error, setError] = useState('')
  const [progressLoading, setProgressLoading] = useState(false)
  const [interviewLoading, setInterviewLoading] = useState(false)
  const [interviewAnswers, setInterviewAnswers] = useState({})
  const [answerEvaluations, setAnswerEvaluations] = useState({})
  const [evaluatingQuestion, setEvaluatingQuestion] = useState(null)

  // Restore the latest candidate after a browser refresh
  useEffect(() => {
    const restoreDashboard = async () => {
      try {
        const savedData = localStorage.getItem(STORAGE_KEY)

        if (!savedData) return

        const savedCandidate = JSON.parse(savedData)
        const candidateId = Number(savedCandidate.candidate_id)

        if (!Number.isInteger(candidateId) || candidateId <= 0) {
          localStorage.removeItem(STORAGE_KEY)
          return
        }

        setJobDescription(savedCandidate.job_description || '')
        setSavedResumeName(savedCandidate.resume_name || '')

        const response = await fetch(
          `${API_URL}/candidates/${candidateId}/analysis`
        )

        const data = await response.json()

        if (!response.ok) {
          throw new Error(data.detail || 'Could not restore saved analysis.')
        }

        setAnalysis({
          ...data,
          candidate_id: candidateId,
        })

        await fetchInterviewQuestions(candidateId)
      } catch (err) {
        setError(
          `${err.message} Please check that the backend is running.`
        )
      } finally {
        setRestoring(false)
      }
    }

    restoreDashboard()
  }, [])

  // Fetch interview questions for the candidate
  const fetchInterviewQuestions = async (candidateId) => {
    if (!candidateId) return

    setInterviewLoading(true)

    try {
      const response = await fetch(
        `${API_URL}/candidates/${candidateId}/interview-questions`
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Could not load interview questions.')
      }

      setInterviewQuestions(data.questions || [])
    } catch (err) {
      setError(err.message || 'Could not load interview questions.')
    } finally {
      setInterviewLoading(false)
    }
  }

  // Analyze the uploaded resume
  const handleAnalyze = async (event) => {
    event.preventDefault()

    if (!resume || !jobDescription.trim()) {
      setError('Please upload a PDF resume and enter a job description.')
      return
    }

    setLoading(true)
    setError('')
    setInterviewQuestions([])
    setInterviewAnswers({})
    setAnswerEvaluations({})

    const formData = new FormData()
    formData.append('resume', resume)
    formData.append('job_description', jobDescription)

    try {
      const response = await fetch(`${API_URL}/upload-resume`, {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Resume analysis failed.')
      }

      if (!data.candidate_id) {
        throw new Error('The server did not return a candidate ID.')
      }

      // Remember the candidate ID and upload details
      const savedData = {
        candidate_id: data.candidate_id,
        resume_name: resume.name,
        job_description: jobDescription,
      }

      localStorage.setItem(STORAGE_KEY, JSON.stringify(savedData))

      setSavedResumeName(resume.name)
      setAnalysis(data)

      await fetchInterviewQuestions(data.candidate_id)
    } catch (err) {
      setError(err.message || 'Something went wrong.')
    } finally {
      setLoading(false)
    }
  }

  // Evaluate an interview answer using the AI backend
  const handleEvaluateAnswer = async (question, skill, index) => {
    const answer = interviewAnswers[index]?.trim()

    if (!answer) {
      setError('Please write your answer before submitting.')
      return
    }

    setEvaluatingQuestion(index)
    setError('')

    try {
      const response = await fetch(
        `${API_URL}/evaluate-interview-answer`,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            question,
            answer,
            skill,
          }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Answer evaluation failed.')
      }

      setAnswerEvaluations((previous) => ({
        ...previous,
        [index]: data.evaluation,
      }))
    } catch (err) {
      setError(err.message || 'Could not evaluate your answer.')
    } finally {
      setEvaluatingQuestion(null)
    }
  }

  // Complete a learning topic and refresh saved progress
  const handleTopicCompletion = async (skill, topic, checked) => {
    if (!analysis?.candidate_id) {
      setError('Please analyze a resume first.')
      return
    }

    if (!checked) {
      setError('Topic completion cannot currently be undone.')
      return
    }

    setProgressLoading(true)
    setError('')

    try {
      const candidateId = analysis.candidate_id

      const response = await fetch(
        `${API_URL}/candidates/${candidateId}/progress`,
        {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ skill, topic }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Could not update progress.')
      }

      const analysisResponse = await fetch(
        `${API_URL}/candidates/${candidateId}/analysis`
      )

      const latestAnalysis = await analysisResponse.json()

      if (!analysisResponse.ok) {
        throw new Error(
          'Progress was saved, but the dashboard could not refresh.'
        )
      }

      setAnalysis({
        ...latestAnalysis,
        candidate_id: candidateId,
      })
    } catch (err) {
      setError(err.message || 'Could not update progress.')
    } finally {
      setProgressLoading(false)
    }
  }

  // Calculate overall learning progress
  const overallProgress =
    typeof analysis?.overall_progress === 'number'
      ? analysis.overall_progress
      : analysis?.overall_progress?.overall_progress ?? 0

  return (
    <div className="app-container">
      <header className="dashboard-header">
        <h1>Career Dashboard</h1>
        <p>Track your skills, career readiness, and learning progress.</p>
      </header>

      {restoring && (
        <p>Restoring your previous career dashboard...</p>
      )}

      {analysis && (
        <section className="stats-grid">
          <div className="stat-card">
            <h3>Career Readiness</h3>
            <h2>{analysis.readiness_score}%</h2>
          </div>

          <div className="stat-card">
            <h3>Skill Match</h3>
            <h2>{analysis.match_percentage}%</h2>
          </div>

          <div className="stat-card">
            <h3>Learning Progress</h3>
            <h2>{overallProgress.toFixed(2)}%</h2>
          </div>
        </section>
      )}

      <section className="analysis-section">
        <h2>Analyze Your Resume</h2>
        <p>
          Upload your resume and enter a job description to discover your skill
          gaps.
        </p>

        {savedResumeName && (
          <p>
            Previously analyzed resume: <strong>{savedResumeName}</strong>
          </p>
        )}

        <form onSubmit={handleAnalyze}>
          <label htmlFor="resume">Upload Resume (PDF)</label>

          <input
            id="resume"
            type="file"
            accept=".pdf,application/pdf"
            onChange={(event) => setResume(event.target.files[0] || null)}
          />

          <label htmlFor="jobDescription">Job Description</label>

          <textarea
            id="jobDescription"
            value={jobDescription}
            onChange={(event) => setJobDescription(event.target.value)}
            placeholder="Paste the job description here..."
            rows="6"
          />

          <button type="submit" disabled={loading || restoring}>
            {loading ? 'Analyzing...' : 'Analyze Resume'}
          </button>
        </form>
      </section>

      {error && <p className="error-message">{error}</p>}

      {analysis && (
        <>
          <section className="results-section">
            <h2>Your Resume Analysis Results</h2>

            <h3>Skills Found in Your Resume</h3>

            <div className="skill-list">
              {analysis.resume_skills?.map((skill) => (
                <span className="skill-tag" key={skill}>
                  {skill}
                </span>
              ))}
            </div>

            <h3>Missing Skills</h3>

            <div className="skill-list">
              {analysis.missing_skills?.length > 0 ? (
                analysis.missing_skills.map((skill) => (
                  <span className="missing-skill-tag" key={skill}>
                    {skill}
                  </span>
                ))
              ) : (
                <p>No missing skills found.</p>
              )}
            </div>

            <h3>Skill Recommendations</h3>

            {analysis.recommendations?.map((item) => (
              <div className="recommendation-item" key={item.skill}>
                <strong>{item.skill}</strong>
                <span>{item.priority} Priority</span>
              </div>
            ))}
          </section>

          <section className="learning-section">
            <h2>Your Interactive Learning Journey</h2>
            <p>Complete each topic to track your learning progress.</p>

            <h3>Overall Progress: {overallProgress.toFixed(2)}%</h3>

            {Object.entries(analysis.learning_plan || {}).map(
              ([skill, topics]) => {
                const skillProgress =
                  analysis.progress_report?.[skill]?.progress_percentage ?? 0

                const completedTopics =
                  analysis.progress_report?.[skill]?.completed_topics_list ||
                  analysis.completed_topics?.[skill] ||
                  []

                return (
                  <div className="learning-card" key={skill}>
                    <h3>{skill}</h3>

                    <p>{skillProgress.toFixed(2)}% completed</p>

                    <progress value={skillProgress} max="100" />

                    {topics.map((topic) => {
                      const isCompleted = completedTopics.includes(topic)

                      return (
                        <label className="topic-item" key={topic}>
                          <input
                            type="checkbox"
                            checked={isCompleted}
                            disabled={isCompleted || progressLoading}
                            onChange={(event) =>
                              handleTopicCompletion(
                                skill,
                                topic,
                                event.target.checked
                              )
                            }
                          />

                          <span>{topic}</span>

                          {isCompleted && <small>✓ Completed</small>}
                        </label>
                      )
                    })}
                  </div>
                )
              }
            )}

            {progressLoading && (
              <p>Updating learning progress...</p>
            )}
          </section>

          <section className="interview-section">
            <h2>Interview Preparation</h2>

            <p>
              Practice these questions and get AI-powered feedback on your
              answers.
            </p>

            {interviewLoading ? (
              <p>Loading interview questions...</p>
            ) : interviewQuestions.length > 0 ? (
              interviewQuestions.map((item, index) => (
                <div
                  className="interview-card"
                  key={`${item.skill}-${index}`}
                >
                  <span className="skill-tag">{item.skill}</span>

                  <h3>Question {index + 1}</h3>

                  <p>{item.question}</p>

                  <textarea
                    className="answer-textarea"
                    placeholder="Write your answer here..."
                    rows="5"
                    value={interviewAnswers[index] || ''}
                    onChange={(event) =>
                      setInterviewAnswers((previous) => ({
                        ...previous,
                        [index]: event.target.value,
                      }))
                    }
                  />

                  <button
                    className="evaluate-button"
                    onClick={() =>
                      handleEvaluateAnswer(
                        item.question,
                        item.skill,
                        index
                      )
                    }
                    disabled={evaluatingQuestion === index}
                  >
                    {evaluatingQuestion === index
                      ? 'Evaluating...'
                      : 'Evaluate My Answer'}
                  </button>

                  {answerEvaluations[index] && (
                    <div className="evaluation-result">
                      <h3>AI Evaluation</h3>

                      <div className="evaluation-score">
                        Score: {answerEvaluations[index].score}/100
                      </div>

                      <h4>Technical Accuracy</h4>
                      <p>{answerEvaluations[index].technical_accuracy}</p>

                      <h4>Completeness</h4>
                      <p>{answerEvaluations[index].completeness}</p>

                      <h4>Clarity</h4>
                      <p>{answerEvaluations[index].clarity}</p>

                      <h4>Strengths</h4>
                      <ul>
                        {answerEvaluations[index].strengths?.map(
                          (strength, i) => (
                            <li key={i}>{strength}</li>
                          )
                        )}
                      </ul>

                      <h4>Areas to Improve</h4>
                      <ul>
                        {answerEvaluations[index].improvements?.map(
                          (improvement, i) => (
                            <li key={i}>{improvement}</li>
                          )
                        )}
                      </ul>

                      <h4>Overall Feedback</h4>
                      <p>{answerEvaluations[index].overall_feedback}</p>

                      <h4>Suggested Stronger Answer</h4>
                      <p>{answerEvaluations[index].suggested_answer}</p>
                    </div>
                  )}
                </div>
              ))
            ) : (
              <p>No interview questions are available for this analysis.</p>
            )}
          </section>
        </>
      )}
    </div>
  )
}

export default App
