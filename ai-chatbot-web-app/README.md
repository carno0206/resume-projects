# AI Chatbot Web App
React frontend with a Node.js HTTP backend. The server forwards the latest conversation to a configurable OpenAI-compatible chat-completions API. The API key is stored on the server only. Messages are kept in memory in the browser and lost on reload.

## Reliability improvements
The backend instructs the model to disclose uncertainty and avoid fabricated citations. Responses are validated for nonempty text. The interface provides a retry button, request timeout and a visible verification warning. These checks do not fact-check answers or guarantee accuracy; the selected model and network still affect quality and speed.

## Setup
1. Install Node.js 22 or newer and run `npm install`.
2. Copy `.env.example` to `.env` (Windows: `Copy-Item .env.example .env` in PowerShell). Set `AI_API_KEY`, `AI_MODEL` and optionally `AI_BASE_URL`. Select a model available to your API account. Never commit `.env`.
3. Terminal 1: `npm run server`.
4. Terminal 2: `npm run dev`. Open the URL printed by Vite.

OpenAI API usage can cost money and is separate from a ChatGPT subscription. For a local alternative, install Ollama, pull a model that fits your computer, use its exact model name, and set the local URL and dummy key shown in `.env.example`. No working API credentials or model are bundled.

This is a local learning prototype, not a public deployment. Add authentication, rate limiting, robust validation and monitoring before exposing it to others. `npm run build` builds only the frontend; the backend remains necessary.
