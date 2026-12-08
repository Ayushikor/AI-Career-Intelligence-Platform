
import { useState } from 'react'
import './Auth.css'

const API_URL = 'http://127.0.0.1:8000'

function Auth({ onLogin }) {
  const [mode, setMode] = useState('login')
  const [fullName, setFullName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')

  const handleSubmit = async (event) => {
    event.preventDefault()
    setError('')
    setSuccess('')
    setLoading(true)

    try {
      const endpoint = mode === 'register' ? '/register' : '/login'

      const body =
        mode === 'register'
          ? { full_name: fullName, email, password }
          : { email, password }

      const response = await fetch(`${API_URL}${endpoint}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(body),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Authentication failed.')
      }

      if (mode === 'register') {
        setMode('login')
        setPassword('')
        setSuccess('Account created successfully. Please log in.')
        return
      }

      if (!data.access_token || !data.user) {
        throw new Error('The server returned an incomplete login response.')
      }

      onLogin(data)
    } catch (err) {
      setError(err.message || 'Something went wrong.')
    } finally {
      setLoading(false)
    }
  }

  const switchMode = () => {
    setMode(mode === 'login' ? 'register' : 'login')
    setError('')
    setSuccess('')
    setPassword('')
  }

  return (
    <main className="auth-page">
      <section className="auth-layout">

        <div className="auth-brand-panel">
          <div className="auth-brand-content">
            <div className="auth-logo">
              <span className="auth-logo-icon">AI</span>
              <span>Career Intelligence</span>
            </div>

            <div className="auth-brand-message">
              <span className="auth-eyebrow">YOUR CAREER. YOUR FUTURE.</span>

              <h1>
                Turn your skills into
                <span> opportunities.</span>
              </h1>

              <p>
                Understand your strengths, discover skill gaps, and build
                a personalized learning path towards your dream career.
              </p>
            </div>

            <div className="auth-features">
              <div className="auth-feature">
                <span className="auth-feature-icon">01</span>
                <div>
                  <strong>AI Resume Analysis</strong>
                  <p>Discover your strengths and missing skills.</p>
                </div>
              </div>

              <div className="auth-feature">
                <span className="auth-feature-icon">02</span>
                <div>
                  <strong>Personalized Learning</strong>
                  <p>Follow a learning journey built around your goals.</p>
                </div>
              </div>

              <div className="auth-feature">
                <span className="auth-feature-icon">03</span>
                <div>
                  <strong>Interview Preparation</strong>
                  <p>Practice questions and receive AI-powered feedback.</p>
                </div>
              </div>
            </div>
          </div>

          <p className="auth-brand-footer">
            Build skills. Build confidence. Build your future.
          </p>
        </div>

        <div className="auth-form-panel">
          <div className="auth-form-card">

            <div className="auth-mobile-logo">
              <span className="auth-logo-icon">AI</span>
              <span>Career Intelligence</span>
            </div>

            <div className="auth-heading">
              <span className="auth-form-eyebrow">
                {mode === 'login' ? 'WELCOME BACK' : 'GET STARTED'}
              </span>

              <h2>
                {mode === 'login'
                  ? 'Welcome back!'
                  : 'Create your account'}
              </h2>

              <p>
                {mode === 'login'
                  ? 'Log in to continue your career journey.'
                  : 'Start building a smarter career journey today.'}
              </p>
            </div>

            <form className="auth-form" onSubmit={handleSubmit}>
              {mode === 'register' && (
                <div className="auth-field">
                  <label htmlFor="fullName">Full Name</label>
                  <input
                    id="fullName"
                    type="text"
                    placeholder="Enter your full name"
                    value={fullName}
                    onChange={(event) => setFullName(event.target.value)}
                    minLength={2}
                    maxLength={100}
                    autoComplete="name"
                    required
                  />
                </div>
              )}

              <div className="auth-field">
                <label htmlFor="email">Email Address</label>
                <input
                  id="email"
                  type="email"
                  placeholder="you@example.com"
                  value={email}
                  onChange={(event) => setEmail(event.target.value)}
                  autoComplete="email"
                  required
                />
              </div>

              <div className="auth-field">
                <label htmlFor="password">Password</label>
                <input
                  id="password"
                  type="password"
                  placeholder="Enter your password"
                  value={password}
                  onChange={(event) => setPassword(event.target.value)}
                  minLength={mode === 'register' ? 8 : 1}
                  maxLength={72}
                  autoComplete={
                    mode === 'login' ? 'current-password' : 'new-password'
                  }
                  required
                />
              </div>

              {error && (
                <div className="auth-message auth-error">
                  {error}
                </div>
              )}

              {success && (
                <div className="auth-message auth-success">
                  {success}
                </div>
              )}

              <button
                className="auth-submit-button"
                type="submit"
                disabled={loading}
              >
                {loading
                  ? 'Please wait...'
                  : mode === 'login'
                    ? 'Log In to Your Account'
                    : 'Create My Account'}
                {!loading && <span>→</span>}
              </button>
            </form>

            <div className="auth-switch-area">
              <span>
                {mode === 'login'
                  ? "Don't have an account?"
                  : 'Already have an account?'}
              </span>

              <button type="button" onClick={switchMode}>
                {mode === 'login' ? 'Sign up' : 'Log in'}
              </button>
            </div>

            <p className="auth-security-note">
              Your career journey starts here.
            </p>
          </div>
        </div>

      </section>
    </main>
  )
}

export default Auth
