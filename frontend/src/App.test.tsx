import { render, screen } from '@testing-library/react'
import { afterEach, expect, test, vi } from 'vitest'
import App from './App'

afterEach(() => {
  vi.unstubAllGlobals()
})

test('shows "API healthy" when /api/health succeeds', async () => {
  // Fake the browser's fetch so the test does not need a running backend.
  vi.stubGlobal(
    'fetch',
    vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ status: 'ok', database: 'ok' }), { status: 200 }),
    ),
  )

  render(<App />)

  expect(await screen.findByText('API healthy')).toBeInTheDocument()
})

test('shows an error when the API is down', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response('', { status: 502 })))

  render(<App />)

  expect(await screen.findByText(/API unreachable/)).toBeInTheDocument()
})
