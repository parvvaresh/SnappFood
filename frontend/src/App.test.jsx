import { render, screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { afterEach, expect, test, vi } from 'vitest'
import App from './App.jsx'

afterEach(() => {
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
})

async function submitComment(text) {
  const user = userEvent.setup()
  render(<App />)
  await user.type(screen.getByRole('textbox'), text)
  await user.click(screen.getByRole('button', { name: 'تحلیل نظر' }))
}

test.each([
  ['HAPPY', /این نظر مثبته/],
  ['SAD', /این نظر منفیه/],
])('shows the %s prediction returned by the API', async (label, expected) => {
  const fetchMock = vi.fn().mockResolvedValue(Response.json({ label, score: 0.5 }))
  vi.stubGlobal('fetch', fetchMock)

  await submitComment('  نظر من  ')

  expect(await screen.findByText(expected)).toBeTruthy()
  const [url, options] = fetchMock.mock.calls[0]
  expect(url).toBe('/api/predict')
  expect(JSON.parse(options.body)).toEqual({ text: 'نظر من' })
})

test('shows an error when the request fails', async () => {
  vi.spyOn(console, 'error').mockImplementation(() => {})
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(null, { status: 500 })))

  await submitComment('نظر')

  expect(await screen.findByRole('alert')).toBeTruthy()
})

test('disables submit while the comment is blank', async () => {
  const user = userEvent.setup()
  render(<App />)
  await user.type(screen.getByRole('textbox'), '   ')
  expect(screen.getByRole('button').disabled).toBe(true)
})
