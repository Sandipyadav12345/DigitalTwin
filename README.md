# Digital Twin

A simple career chatbot built with Python, Gradio, and OpenAI. It presents itself as a digital twin of Sandip Yadav and answers questions about his background, education, skills, projects, and career interests.

The twin uses `summary.txt` and `linkedin.pdf` as source context. It can also use Pushover notifications to record a visitor's contact details or an unanswered question.

## How It Works

- `app.py` starts the Gradio chat interface and sends conversation messages to OpenAI.
- `context.py` reads `summary.txt` and `linkedin.pdf`, then creates the twin's system prompt.
- `tools.py` defines two function tools: recording visitor interest and recording unknown questions.
- `styles.py` provides example questions, CSS, and small browser behavior for the interface.

## Requirements

- Windows with Python 3.10 or newer
- A Google AI API key with access to the configured Gemini model
- Optional Pushover account and credentials for notifications

## Setup

1. Open a terminal in this project folder.

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks the activation script, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. Create a `.env` file in the project folder:

```env
GOOGLE_API_KEY=your_google_ai_api_key
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_application_token
```

`GOOGLE_API_KEY` is required for AI-generated answers. The app uses Google's OpenAI-compatible API endpoint with the Gemini model configured in `app.py`. The Pushover values are optional but needed for contact and unknown-question notifications.

The app also works without credentials. If `GOOGLE_API_KEY` is empty, it serves answers from `summary.txt` using local fallback logic. If Pushover credentials are empty, notification tools are skipped without crashing the app.

## Run the App

### Windows one-click option

Double-click `run.bat`. It creates `.venv` when needed, installs dependencies, creates `.env` if missing, opens the app in a browser, and keeps the terminal open until you stop the app.

### Manual option

```powershell
python app.py
```

Open the local URL printed in the terminal, usually `http://127.0.0.1:7860`.

## Using the Twin

Open the app and choose an example question or type your own. Questions can cover:

- Background and education
- Technical skills
- Projects and experience
- Career interests
- How to get in touch

When a visitor provides an email, the twin can use the `record_user_details` tool. When it cannot answer a question from the supplied context, it should use `record_unknown_question` and tell the visitor that it does not know.

## Customize the Persona

1. Edit `summary.txt` for the person's biography and interests.
2. Replace `linkedin.pdf` with the person's LinkedIn export or another career-focused PDF.
3. Edit `context.py` to change the persona rules or response style.
4. Edit `EXAMPLES` in `styles.py` to change the suggested questions.
5. Change `MODEL_NAME` in `app.py` to use another Gemini model available to your API key.

Keep `summary.txt` and `linkedin.pdf` in the project root because `context.py` loads them by relative filename.

## Project Files

| File | Purpose |
|---|---|
| `app.py` | Starts Gradio and connects chat messages to OpenAI |
| `context.py` | Builds the digital twin system prompt from profile data |
| `tools.py` | Sends Pushover notifications for leads and unknown questions |
| `styles.py` | Defines the interface examples, CSS, and browser JavaScript |
| `summary.txt` | Plain-text career and personal context |
| `linkedin.pdf` | LinkedIn or resume PDF used as additional context |
| `requirements.txt` | Python dependencies |

## Troubleshooting

- **AI service unavailable:** Confirm `GOOGLE_API_KEY` is set in `.env`, the key is valid, and `MODEL_NAME` in `app.py` is available to your Google AI account. Check the terminal for the underlying API error.
- **No notifications:** Check `PUSHOVER_USER` and `PUSHOVER_TOKEN`, plus your Pushover account status.
- **PDF text is missing:** PDF text extraction may be incomplete. Add important facts to `summary.txt` for more reliable answers.
- **Port already in use:** Stop the existing process or change the `gradio.ChatInterface(...).launch(...)` configuration to use another port.

## Privacy

The app sends chat content and profile context to OpenAI and may send visitor details or unanswered questions to Pushover. Do not enter secrets or sensitive personal information unless you intend to transmit and store it through those services.
