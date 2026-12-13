# 🎓 Campus Placement WhatsApp Bot

A WhatsApp assistant that helps students find the campus drives they are eligible for, and lets the placement cell manage drives by editing a spreadsheet.

## Demo

[▶ Watch the 75-second demo](https://drive.google.com/file/d/1H7pQfOlXet8UJxlwKIJM-WvpMAEkKWf8/view?usp=sharing)

_(Voiceover is AI-generated. All data shown is fictional sample data.)_

## What it does

- **Student onboarding:** collects name, branch, CGPA and backlogs in chat, after telling the student what data is saved
- **Rule-based eligibility engine:** lists only the drives a student qualifies for; applying is refused for ineligible students. Eligibility is plain code, never left to an AI
- **Drive interest:** students note interest and get the official registration link and deadline
- **FAQ answers:** answered from a college-managed file
- **Human handoff:** questions the bot can't answer go to the placement officer
- **Easy management:** the placement officer edits `drives.csv` and `faq.txt`; changes apply without a restart
- **Data deletion:** students can remove their data with one command (`delete my data`)

## Design decisions

- **Deterministic first, AI second.** Eligibility and applications are plain code, so answers about a student's career are never guessed. The optional Gemini layer only answers FAQ-style questions, is told to answer strictly from the provided data, and hands off when unsure.
- **Works with no AI cost.** If no API key is set, or the API fails or hits a limit, the bot falls back to keyword matching on the FAQ file, then to human handoff.
- **Reliability and safety:** webhook signature verification (`X-Hub-Signature-256`), duplicate-message handling for Meta's retries, a daily limit on free-text questions per user, and input validation during onboarding.
- **Model choice:** I timed several Gemini models; the default I first tried took 38 seconds per reply, so I switched to a lighter one that replies in about 1.3 seconds.

## Tech stack

| Technology         | Purpose                      |
| ------------------ | ---------------------------- |
| Python             | Application logic            |
| FastAPI            | Web framework and webhook    |
| WhatsApp Cloud API | Messaging                    |
| SQLite             | Student and application data |
| Gemini API         | Optional FAQ answers         |

## Run it locally

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in the values.
3. Start the app:
   ```
   uvicorn app:app --port 8000
   ```
4. Expose it with a tunnel (for example Cloudflare Tunnel) and set the webhook URL to `https://<your-tunnel-url>/webhook` in the Meta developer dashboard, subscribing to `messages`.

## Data and status

All drives, companies and FAQ content in this repository are **fictional sample data**.

**Status:** working prototype tested on the WhatsApp test number. Not deployed for real users.

Before a real launch it would need:

- A college-owned WhatsApp Business account
- A permanent access token
- Always-on hosting
- Approved message templates for reminders
- A data protection review

## Possible next steps

Deadline reminders via approved templates, an admin dashboard, resume upload and shortlisting, and placement analytics.
