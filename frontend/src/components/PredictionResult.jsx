const LABEL_TEXT = {
  HAPPY: 'این نظر مثبته :)',
  SAD: 'این نظر منفیه :(',
}

export default function PredictionResult({ label }) {
  return <h2 aria-live="polite">پیش‌بینی احساس: {LABEL_TEXT[label]}</h2>
}
