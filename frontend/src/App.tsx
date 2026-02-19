import { useState, useRef, useCallback } from 'react'
import './index.css' // Ensure we use index.css variables

type AppState = 'upload' | 'loading' | 'result' | 'error'

const STAGES = [
  'Reading the ink of your soul...',
  'Analyzing the hidden emotions...',
  'Composing a melody from the heart...',
  'Finalizing your masterpiece...',
]

function App() {
  const [state, setState] = useState<AppState>('upload')
  const [file, setFile] = useState<File | null>(null)
  const [preview, setPreview] = useState<string | null>(null)
  const [audioUrl, setAudioUrl] = useState<string | null>(null)
  const [error, setError] = useState<string>('')
  const [stage, setStage] = useState(0)
  const [dragging, setDragging] = useState(false)
  const inputRef = useRef<HTMLInputElement>(null)

  const handleFile = useCallback((f: File) => {
    if (!f.type.startsWith('image/')) return
    setFile(f)
    const reader = new FileReader()
    reader.onload = (e) => setPreview(e.target?.result as string)
    reader.readAsDataURL(f)
  }, [])

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault()
    setDragging(false)
    if (e.dataTransfer.files[0]) handleFile(e.dataTransfer.files[0])
  }, [handleFile])

  const handleGenerate = async () => {
    if (!file) return

    setState('loading')
    setStage(0)

    const stageInterval = setInterval(() => {
      setStage(prev => (prev < STAGES.length - 1 ? prev + 1 : prev))
    }, 8000)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await fetch('http://localhost:8000/generate', {
        method: 'POST',
        body: formData,
      })

      clearInterval(stageInterval)

      if (!response.ok) {
        const data = await response.json().catch(() => null)
        const msg = data?.error || `Server error (${response.status})`
        throw new Error(msg)
      }

      const blob = await response.blob()
      const url = URL.createObjectURL(blob)
      setAudioUrl(url)
      setState('result')
    } catch (err) {
      clearInterval(stageInterval)
      setError(err instanceof Error ? err.message : 'Something went wrong')
      setState('error')
    }
  }

  const reset = () => {
    setState('upload')
    setFile(null)
    setPreview(null)
    setAudioUrl(null)
    setError('')
    setStage(0)
  }

  return (
    <div className="app-container">
      <div className="header-section">
        <h1>Turn Words into Melodies</h1>
        <p className="subtitle">Upload a poem. Witness it become a song.</p>
      </div>

      {state === 'upload' && (
        <div className="glass-pane">
          <div
            className={`upload-zone ${dragging ? 'dragging' : ''}`}
            onClick={() => inputRef.current?.click()}
            onDragOver={(e) => { e.preventDefault(); setDragging(true) }}
            onDragLeave={() => setDragging(false)}
            onDrop={handleDrop}
          >
            <input
              ref={inputRef}
              type="file"
              accept="image/*"
              style={{ display: 'none' }}
              onChange={(e) => e.target.files?.[0] && handleFile(e.target.files[0])}
            />

            {preview ? (
              <div className="preview-wrapper">
                <img src={preview} alt="Preview" className="preview-img" />
              </div>
            ) : (
              <>

                <p className="upload-text-main">Drop your poem here</p>
                <p className="upload-text-sub">or click to browse your files</p>
              </>
            )}
          </div>

          {file && (
            <div className="file-info">
              <span>{file.name}</span>
              <span>{(file.size / 1024).toFixed(0)} KB</span>
            </div>
          )}

          <button
            className="primary-btn"
            disabled={!file}
            onClick={handleGenerate}
          >
            Generate Music
          </button>
        </div>
      )}

      {state === 'loading' && (
        <div className="glass-pane loading-content">
          <div className="visualizer-ring"></div>
          <h2 className="loading-stage-text">{STAGES[stage]}</h2>
          <p className="upload-text-sub">This usually takes about 30 seconds</p>
        </div>
      )}

      {state === 'result' && audioUrl && (
        <div className="glass-pane result-content">
          <div className="vinyl-record">
            <div className="vinyl-center"></div>
          </div>
          <h2>Your Masterpiece is Ready</h2>
          <audio controls autoPlay src={audioUrl} className="custom-audio-player" />

          <div className="action-row">
            <a className="download-btn-style secondary-btn" href={audioUrl} download="poem_music.wav">
              Download WAV
            </a>
            <button className="secondary-btn" onClick={reset}>
              Create New
            </button>
          </div>
        </div>
      )}

      {state === 'error' && (
        <div className="glass-pane result-content">
          <span className="upload-icon" style={{ color: '#ef4444' }}>⚠️</span>
          <h2>Composition Failed</h2>
          <p style={{ marginBottom: '2rem', color: '#f87171' }}>{error}</p>
          <button className="secondary-btn" onClick={reset}>
            Try Again
          </button>
        </div>
      )}
    </div>
  )
}

export default App
