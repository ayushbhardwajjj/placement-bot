# Campus Placement WhatsApp Bot

A WhatsApp assistant that helps students find the campus drives they are eligible for,
and lets the placement cell manage drives by editing a spreadsheet.

## Demo

(paste your video link and 3-4 screenshots here)

## What it does

- Onboards students through chat: name, branch, CGPA, backlogs (with consent notice)
- **Rule-based eligibility engine**: `drives` lists only drives the student qualifies for;
  `apply` refuses ineligible students (eligibility is plain code, never left to an AI)
- Students note interest in a drive and get the official registration link and deadline
- Answers placement FAQs from a college-managed file
- Hands off to the placement officer when it cannot answer
- Placement officer updates `drives.csv` and `faq.txt`; changes go live with no restart
- Students can delete their data with one command (`delete my data`)

## Design decisions

- **Deterministic first, AI second.** Eligibility and applications are plain code so answers about
  a student's career are never guessed. The optional LLM layer (Gemini) only answers FAQ-style
  questions, is told to answer strictly from provided data, and hands off when unsure.
- **Works with zero AI cost.** If no API key is set, or the API fails or hits a limit, the bot
  falls back to keyword matching on the FAQ file, then to human handoff.
- **Reliability and safety:** webhook signature verification (X-Hub-Signature-256), duplicate
  message handling for Meta's retries, per-user daily rate limit on AI calls, input validation
  during onboarding.

## Tech

Python, FastAPI, WhatsApp Cloud API, SQLite, optional Gemini API

## Run it locally

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in the values
3. `uvicorn app:app --port 8000`
4. Expose it with a tunnel (for example cloudflared) and set the webhook URL to
   `https://<tunnel-address>/webhook` in the Meta developer dashboard, subscribing to `messages`

## Data and status

- All drives, companies and FAQ content in this repo are **fictional sample data**.
- Status: working prototype tested on the WhatsApp test number. Not deployed for real users.
- Before a real launch it would need: a college-owned WhatsApp Business account, a permanent
  access token, always-on hosting, approved message templates for reminders, and a data
  protection review.

## Possible next steps

Deadline reminders via approved templates, an admin dashboard, resume upload and shortlisting,
and placement analytics.
