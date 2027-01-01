import { useState } from 'react'
import { predictSentiment } from './api/sentiment.js'
import CommentForm from './components/CommentForm.jsx'
import Loader from './components/Loader.jsx'
import PredictionResult from './components/PredictionResult.jsx'

export default function App() {
  const [prediction, setPrediction] = useState(null)
  const [hasError, setHasError] = useState(false)
  const [isLoading, setIsLoading] = useState(false)

  async function handleSubmit(text) {
    setIsLoading(true)
    setHasError(false)
    setPrediction(null)
    try {
      setPrediction(await predictSentiment(text))
    } catch (error) {
      console.error(error)
      setHasError(true)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <main className="content-wrapper">
      <h1>تحلیل احساسات کامنت‌های اسنپ‌فود</h1>
      <CommentForm onSubmit={handleSubmit} disabled={isLoading} />
      {prediction && <PredictionResult label={prediction.label} />}
      {hasError && (
        <p className="error" role="alert">
          ارتباط با سرور برقرار نشد. لطفاً دوباره تلاش کنید.
        </p>
      )}
      {isLoading && <Loader />}
    </main>
  )
}
