
import { useState } from 'react'

function App() {
  const [resume, setResume] = useState(null)
  const [jobDescription, setJobDescription] = useState('')
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [progressLoading, setProgressLoading] = useState(false)

  const handleAnalyze = async (event) => {
    event.preventDefault()

    if (!resume || !jobDescription.trim()) {
      setError('Please select a PDF resume and enter a job description.')
      return
    }

    const formData = new FormData()
    formData.append('resume', resume)
    formData.append('job_description', jobDescription)

    try {
      setLoading(true)
      setError('')
      setAnalysis(null)

      const response = await fetch(
        'http://127.0.0.1:8000/upload-resume',
        {
          method: 'POST',
          body: formData,
        }
      )

      const data = await response.json()

      if (!response.ok) {
        const message =
          typeof data.detail === 'string'
            ? data.detail
            : JSON.stringify(data.detail || 'Resume analysis failed.')

        throw new Error(message)
      }

      setAnalysis(data)
    } catch (err) {
      setError(err.message || 'Could not connect to the backend.')
    } finally {
      setLoading(false)
    }
  }

  const handleTopicCompletion = async (skill, topic, checked) => {
    if (!analysis?.candidate_id) {
      setError('Please analyze a resume before updating learning progress.')
      return
    }

    if (!checked) {
      setError('Topic completion cannot currently be undone.')
      return
    }

    try {
      setProgressLoading(true)
      setError('')

      const response = await fetch(
        `http://127.0.0.1:8000/candidates/${analysis.candidate_id}/progress`,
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
        throw new Error(
          typeof data.detail === 'string'
            ? data.detail
            : JSON.stringify(data.detail || 'Could not update progress.')
        )
      }

      setAnalysis((previous) => ({
        ...previous,
        completed_topics: data.completed_topics,
        progress_report: data.progress_report,
        overall_progress: data.overall_progress,
        progress_summary: data.progress_summary,
      }))
    } catch (err) {
      setError(err.message || 'Could not update learning progress.')
    } finally {
      setProgressLoading(false)
    }
  }

  const overallProgress =
    typeof analysis?.overall_progress === 'number'
      ? analysis.overall_progress
      : analysis?.overall_progress?.overall_progress ?? 0

  return (
    <div className="min-h-screen bg-slate-100 flex">

      {/* Sidebar */}
      <aside className="w-64 bg-slate-900 text-white p-6 hidden md:block">
        <h1 className="text-2xl font-bold mb-10">CareerAI</h1>

        <nav className="space-y-4">
          <p className="text-blue-400 font-semibold">Dashboard</p>
          <p className="text-slate-300">Resume Analysis</p>
          <p className="text-slate-300">Skill Gap Analysis</p>
          <p className="text-slate-300">Learning Path</p>
          <p className="text-slate-300">Interview Preparation</p>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 p-6 md:p-8">

        {/* Header */}
        <header className="mb-8">
          <h2 className="text-3xl font-bold text-slate-800">
            Career Dashboard
          </h2>
          <p className="text-slate-500 mt-2">
            Track your skills, career readiness, and learning progress.
          </p>
        </header>

        {/* Summary Cards */}
        <section className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">

          <div className="bg-white p-6 rounded-xl shadow-sm">
            <p className="text-slate-500">Career Readiness</p>
            <h3 className="text-3xl font-bold text-blue-600 mt-3">
              {analysis ? `${analysis.readiness_score}%` : '—'}
            </h3>
          </div>

          <div className="bg-white p-6 rounded-xl shadow-sm">
            <p className="text-slate-500">Skill Match</p>
            <h3 className="text-3xl font-bold text-green-600 mt-3">
              {analysis ? `${analysis.match_percentage}%` : '—'}
            </h3>
          </div>

          <div className="bg-white p-6 rounded-xl shadow-sm">
            <p className="text-slate-500">Learning Progress</p>
            <h3 className="text-3xl font-bold text-purple-600 mt-3">
              {analysis ? `${overallProgress}%` : '—'}
            </h3>
          </div>

        </section>

        {/* Resume Upload */}
        <section className="bg-white p-8 rounded-xl shadow-sm mb-8">

          <h3 className="text-xl font-bold text-slate-800 mb-2">
            Analyze Your Resume
          </h3>

          <p className="text-slate-500 mb-6">
            Upload your resume and enter a job description to discover your skill gaps.
          </p>

          <form onSubmit={handleAnalyze} className="space-y-5">

            <div>
              <label className="block text-sm font-medium text-slate-700 mb-2">
                Upload Resume (PDF)
              </label>

              <input
                type="file"
                accept=".pdf,application/pdf"
                onChange={(event) =>
                  setResume(event.target.files[0] || null)
                }
                className="w-full border border-slate-300 rounded-lg p-3"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-slate-700 mb-2">
                Job Description
              </label>

              <textarea
                value={jobDescription}
                onChange={(event) => setJobDescription(event.target.value)}
                placeholder="Paste the job description here..."
                rows="5"
                className="w-full border border-slate-300 rounded-lg p-3 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <button
              type="submit"
              disabled={loading}
              className="bg-blue-600 hover:bg-blue-700 disabled:bg-blue-300 text-white font-semibold px-6 py-3 rounded-lg"
            >
              {loading ? 'Analyzing...' : 'Analyze Resume'}
            </button>

          </form>

          {error && (
            <p className="mt-4 text-red-600">{error}</p>
          )}

        </section>

        {/* Analysis Results */}
        {analysis && (
          <section className="bg-white p-8 rounded-xl shadow-sm mb-8">

            <h3 className="text-xl font-bold text-slate-800 mb-6">
              Your Resume Analysis Results
            </h3>

            <div className="mb-6">
              <h4 className="font-semibold text-slate-700 mb-3">
                Skills Found in Your Resume
              </h4>

              <div className="flex flex-wrap gap-2">
                {analysis.resume_skills?.map((skill) => (
                  <span
                    key={skill}
                    className="bg-blue-100 text-blue-700 px-3 py-2 rounded-lg text-sm"
                  >
                    {skill}
                  </span>
                ))}
              </div>
            </div>

            <div className="mb-6">
              <h4 className="font-semibold text-slate-700 mb-3">
                Missing Skills
              </h4>

              <div className="flex flex-wrap gap-2">
                {analysis.missing_skills?.length > 0 ? (
                  analysis.missing_skills.map((skill) => (
                    <span
                      key={skill}
                      className="bg-red-100 text-red-700 px-3 py-2 rounded-lg text-sm"
                    >
                      {skill}
                    </span>
                  ))
                ) : (
                  <p className="text-green-600">
                    No missing skills found!
                  </p>
                )}
              </div>
            </div>

            <div>
              <h4 className="font-semibold text-slate-700 mb-3">
                Skill Recommendations
              </h4>

              <div className="space-y-3">
                {analysis.recommendations?.map((item) => (
                  <div
                    key={item.skill}
                    className="flex justify-between items-center border-b border-slate-100 pb-3"
                  >
                    <span className="text-slate-700">{item.skill}</span>
                    <span className="text-sm font-semibold text-blue-600">
                      {item.priority} Priority
                    </span>
                  </div>
                ))}
              </div>
            </div>

          </section>
        )}

        {/* Interactive Learning Journey */}
        {analysis && (
          <section className="bg-white p-8 rounded-xl shadow-sm">

            <h3 className="text-xl font-bold text-slate-800 mb-2">
              Your Interactive Learning Journey
            </h3>

            <p className="text-slate-500 mb-6">
              Complete each topic to track your learning progress.
            </p>

            <div className="mb-8">
              <div className="flex justify-between mb-2">
                <span className="font-semibold text-slate-700">
                  Overall Progress
                </span>
                <span className="font-semibold text-purple-600">
                  {overallProgress}%
                </span>
              </div>

              <div className="w-full bg-slate-200 rounded-full h-3">
                <div
                  className="bg-purple-600 h-3 rounded-full transition-all"
                  style={{ width: `${overallProgress}%` }}
                />
              </div>
            </div>

            {Object.entries(analysis.learning_plan || {}).map(
              ([skill, topics]) => {
                const progress = analysis.progress_report?.[skill]
                const completed = analysis.completed_topics?.[skill] || []

                return (
                  <div
                    key={skill}
                    className="border border-slate-200 rounded-xl p-5 mb-5"
                  >

                    <div className="flex justify-between items-center mb-4">
                      <h4 className="text-lg font-bold text-slate-800">
                        {skill}
                      </h4>

                      <span className="text-sm font-semibold text-blue-600">
                        {progress?.progress_percentage ?? 0}% completed
                      </span>
                    </div>

                    <div className="w-full bg-slate-200 rounded-full h-2 mb-5">
                      <div
                        className="bg-blue-600 h-2 rounded-full transition-all"
                        style={{
                          width: `${progress?.progress_percentage ?? 0}%`,
                        }}
                      />
                    </div>

                    <div className="space-y-3">
                      {topics.map((topic) => {
                        const isCompleted = completed.includes(topic)

                        return (
                          <label
                            key={topic}
                            className="flex items-center gap-3 text-slate-700 cursor-pointer"
                          >
                            <input
                              type="checkbox"
                              checked={isCompleted}
                              disabled={progressLoading || isCompleted}
                              onChange={(event) =>
                                handleTopicCompletion(
                                  skill,
                                  topic,
                                  event.target.checked
                                )
                              }
                              className="w-4 h-4 accent-blue-600"
                            />

                            <span
                              className={
                                isCompleted
                                  ? 'line-through text-slate-400'
                                  : ''
                              }
                            >
                              {topic}
                            </span>

                            {isCompleted && (
                              <span className="text-xs text-green-600 font-semibold">
                                Completed
                              </span>
                            )}
                          </label>
                        )
                      })}
                    </div>

                  </div>
                )
              }
            )}

            {progressLoading && (
              <p className="text-blue-600 mt-4">
                Saving your learning progress...
              </p>
            )}

          </section>
        )}

      </main>
    </div>
  )
}

export default App
