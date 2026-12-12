🎓 Campus Placement WhatsApp Bot

A WhatsApp assistant that helps students find the campus drives they are eligible for, and lets the placement cell manage drives by editing a spreadsheet.

---

🎬 Demo

Paste your demo video link and add 3–4 screenshots here.

---

✨ What It Does

- Student Onboarding: Onboards students through chat, collecting their name, branch, CGPA, and backlogs, with a consent notice.
- Rule-Based Eligibility Engine: Lists only the drives a student qualifies for. Applying is refused for ineligible students. Eligibility is handled by plain code, never left to an AI.
- Drive Interest & Registration: Students can note interest in a drive and receive the official registration link and deadline.
- Placement FAQs: Answers placement-related questions using a college-managed file.
- Human Handoff: Hands off to the placement officer when the bot cannot answer.
- Easy Drive Management: The placement officer updates "drives.csv" and "faq.txt"; changes go live without restarting the application.
- Data Deletion: Students can delete their data with one command: "delete my data".

---

🧠 Design Decisions

Deterministic First, AI Second

Eligibility and applications are handled using plain code so answers about a student's career are never guessed.

The optional LLM layer (Gemini) only answers FAQ-style questions. It is instructed to answer strictly from the provided data and hand off to a human when unsure.

Zero AI Cost Option

The bot works without AI costs. If no API key is configured, or the API fails or reaches a usage limit, the bot falls back to keyword matching against the FAQ file, followed by human handoff when needed.

Reliability & Safety

- Webhook signature verification using "X-Hub-Signature-256"
- Duplicate message handling for Meta's retries
- Per-user daily rate limiting on AI calls
- Input validation during student onboarding

---

🛠️ Tech Stack

Technology| Purpose
Python| Application logic
FastAPI| Web application framework
WhatsApp Cloud API| WhatsApp messaging integration
SQLite| Data storage
Gemini API| Optional AI-powered FAQ responses

---

🚀 Run It Locally

1. Install dependencies

pip install -r requirements.txt

2. Configure environment variables

Copy ".env.example" to ".env" and fill in the required values.

3. Start the application

uvicorn app:app --port 8000

4. Configure the webhook

Expose the application using a tunnel (for example, Cloudflare Tunnel) and set the webhook URL to "https://<your-tunnel-url>/webhook" in the Meta developer dashboard, subscribing to "messages".

---

📊 Data & Status

All drives, companies, and FAQ content in this repository are fictional sample data.

Status: Working prototype tested on the WhatsApp test number. Not deployed for real users.

Before a Real Launch

- A college-owned WhatsApp Business account
- A permanent access token
- Always-on hosting
- Approved message templates for reminders
- A data protection review

---

🔮 Possible Next Steps

- Deadline reminders via approved templates
- An admin dashboard
- Resume upload and shortlisting
- Placement analytics
