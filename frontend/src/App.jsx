
import { useState } from 'react'
import './App.css'

function App() {
  const [resume, setResume] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [analysis, setAnalysis] = useState(null)
  const [interviewQuestions, setInterviewQuestions] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [progressLoading, setProgressLoading] = useState(false)
  const [interviewLoading, setInterviewLoading] = useState(false)

  const handleAnalyze = async (event) => {
    event.preventDefault()

    if (!resume || !jobDescription.trim()) {
      setError('Please upload a PDF resume and enter a job description.')
      return
    }

    setLoading(true)
    setError('')
    setAnalysis(null)
    setInterviewQuestions([])

    const formData = new FormData()
    formData.append('resume', resume)
    formData.append('job_description', jobDescription)

    try {
      const response = await fetch('http://127.0.0.1:8000/upload-resume', {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Resume analysis failed.')
      }

      setAnalysis(data)
      await fetchInterviewQuestions(data.candidate_id)
    } catch (err) {
      setError(err.message || 'Something went wrong.')
    } finally {
      setLoading(false)
    }
  }

  const fetchInterviewQuestions = async (candidateId) => {
    if (!candidateId) return

    setInterviewLoading(true)

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/candidates/${candidateId}/interview-questions`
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
      const response = await fetch(
        `http://127.0.0.1:8000/candidates/${analysis.candidate_id}/progress`,
        {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ skill, topic }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Could not update progress.')
      }

      setAnalysis((previous) => ({
        ...previous,
        completed_topics: data.completed_topics,
        progress_report: data.progress_report,
        overall_progress: data.overall_progress,
        progress_summary: data.progress_summary,
      }))
    } catch (err) {
      setError(err.message || 'Could not update progress.')
    } finally {
      setProgressLoading(false)
    }
  }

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

        <form onSubmit={handleAnalyze}>
          <label htmlFor="resume">Upload Resume (PDF)</label>
          <input
            id="resume"
            type="file"
            accept=".pdf,application/pdf"
            onChange={(event) => setResume(event.target.files[0])}
          />

          <label htmlFor="jobDescription">Job Description</label>
          <textarea
            id="jobDescription"
            value={jobDescription}
            onChange={(event) => setJobDescription(event.target.value)}
            placeholder="Paste the job description here..."
            rows="6"
          />

          <button type="submit" disabled={loading}>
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
                  analysis.completed_topics?.[skill] || []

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
                          {isCompleted && <small>Completed</small>}
                        </label>
                      )
                    })}
                  </div>
                )
              }
            )}

            {progressLoading && <p>Updating learning progress...</p>}
          </section>

          <section className="interview-section">
            <h2>Interview Preparation</h2>
            <p>
              Practice these questions based on the skills you need to improve.
            </p>

            {interviewLoading ? (
              <p>Loading interview questions...</p>
            ) : interviewQuestions.length > 0 ? (
              interviewQuestions.map((item, index) => (
                <div className="interview-card" key={`${item.skill}-${index}`}>
                  <span className="skill-tag">{item.skill}</span>
                  <h3>Question {index + 1}</h3>
                  <p>{item.question}</p>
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
