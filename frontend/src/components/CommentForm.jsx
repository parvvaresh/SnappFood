import { useState } from 'react'

// Must match the limit in backend/app/schemas.py
const MAX_TEXT_LENGTH = 5000

export default function CommentForm({ onSubmit, disabled }) {
  const [text, setText] = useState('')
  const trimmedText = text.trim()

  function handleSubmit(event) {
    event.preventDefault()
    onSubmit(trimmedText)
  }

  return (
    <form className="comment-form" onSubmit={handleSubmit}>
      <textarea
        aria-label="متن نظر"
        rows="4"
        maxLength={MAX_TEXT_LENGTH}
        placeholder="نظر خود را اینجا وارد کنید..."
        value={text}
        onChange={(event) => setText(event.target.value)}
      />
      <button type="submit" disabled={disabled || !trimmedText}>
        تحلیل نظر
      </button>
    </form>
  )
}
