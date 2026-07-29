# MindBridge AI — Mental Health Awareness & Suicide Prevention Agent

> An AI-powered mental wellness companion built with **Python Flask** and **IBM watsonx.ai (Granite models)**.

---

## Features

| Module | Description |
|---|---|
| **AI Chat** | Empathetic chatbot powered by `ibm/granite-3-3-8b-instruct` with full conversation memory |
| **Risk Detection** | Real-time keyword-based crisis detection with automatic helpline display |
| **Mood Tracker** | Log, visualise, and trend daily mood scores (1–5 scale) |
| **Stress Assessment** | PSS-10 inspired 10-question stress check with score, level, and advice |
| **Self-Care Tips** | Personalised wellness recommendations based on mood + stress |
| **Crisis Resources** | Curated helplines for India, US, UK, Australia, Canada & International |
| **Emergency Contacts** | Per-session emergency contacts stored in browser session |
| **User Profile** | Name, region, therapy status, preferred name |
| **Admin Panel** | View and hot-reload agent instructions at `/admin/` |
| **AGENT_INSTRUCTIONS** | Fully editable Python dict to customise persona, tone, safety protocols, and more |

---

## Project Structure

```
mental_health_agent/
├── app.py                          # Flask application factory + entry point
├── requirements.txt                # Python dependencies
├── .env                            # Credentials (never commit this file)
├── .env.sample                     # Safe template to share
│
├── modules/
│   ├── agent_instructions.py       # AGENT_INSTRUCTIONS dict + system prompt builder
│   ├── watsonx_client.py           # IBM watsonx.ai SDK wrapper (singleton)
│   ├── risk_detector.py            # Crisis keyword detection
│   └── wellness.py                 # Mood, stress, self-care logic
│
├── routes/
│   ├── main.py                     # Home, Dashboard, Crisis pages
│   ├── chat.py                     # AI chat API + risk response
│   ├── wellness.py                 # Mood log, stress assessment, self-care
│   ├── profile.py                  # User profile + emergency contacts
│   └── admin.py                    # Agent instructions viewer + hot-reload
│
├── templates/
│   ├── base.html                   # Shared layout (navbar, footer, crisis banner)
│   ├── index.html                  # Landing page
│   ├── dashboard.html              # Wellness dashboard
│   ├── chat.html                   # Chat interface
│   ├── mood.html                   # Mood tracker
│   ├── stress.html                 # Stress assessment
│   ├── selfcare.html               # Self-care recommendations
│   ├── crisis.html                 # Crisis resources
│   ├── profile.html                # User profile
│   └── admin.html                  # Admin / agent instructions
│
└── static/
    ├── css/style.css               # Custom responsive styles
    └── js/
        ├── app.js                  # Shared utilities (mood chart)
        ├── chat.js                 # Chat page logic
        ├── dashboard.js            # Dashboard quick actions
        ├── mood.js                 # Mood selector + log
        ├── stress.js               # Stress assessment flow + gauge
        └── profile.js              # Profile save + contact CRUD
```

---

## Quick Start

### 1. Prerequisites

- Python 3.10+ 
- An IBM Cloud account with watsonx.ai access
- IBM Cloud API Key and Project ID

### 2. Clone / navigate to the project

```bash
cd mental_health_agent
```

### 3. Create and activate a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure credentials

The `.env` file is already pre-filled with your IBM credentials. To update them:

```
IBM_API_KEY=<your_ibm_cloud_api_key>
IBM_PROJECT_ID=<your_ibm_project_id>
IBM_WATSONX_URL=https://us-south.ml.cloud.ibm.com
FLASK_SECRET_KEY=<generate-a-long-random-string>
```

Generate a secure Flask secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 6. Run the app

```bash
python app.py
```

Open your browser at **http://localhost:5000**

---

## Customising the AI Agent

Edit [`modules/agent_instructions.py`](modules/agent_instructions.py) to change:

| Section | What it controls |
|---|---|
| `persona` | Who MindBridge presents itself as |
| `tone` | Communication style and approach |
| `expertise` | Topics the AI actively supports |
| `out_of_scope` | Topics redirected to professionals |
| `safety_guidelines` | Crisis response protocol |
| `crisis_keywords` | Phrases that trigger safety responses |
| `crisis_resources` | Helpline numbers by region |
| `model_id` | Granite model to use |
| `generation_params` | Temperature, max tokens, etc. |

After editing, click **Reload System Prompt** at `/admin/` — no restart needed.

---

## Production Deployment

### Using Gunicorn (recommended for Linux/macOS)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 "app:create_app()"
```

### Using Waitress (recommended for Windows)

```bash
pip install waitress
waitress-serve --host=0.0.0.0 --port=5000 app:app
```

### Environment checklist before deploying

- [ ] Set `FLASK_DEBUG=False`
- [ ] Use a strong, unique `FLASK_SECRET_KEY`
- [ ] Serve behind HTTPS (use nginx / Caddy reverse proxy)
- [ ] Set `SESSION_COOKIE_SECURE=True` in `app.py` for HTTPS deployments
- [ ] Never commit `.env` to version control

### Docker (optional)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]
```

```bash
docker build -t mindbridge-ai .
docker run -p 5000:5000 --env-file .env mindbridge-ai
```

---

## IBM watsonx.ai Configuration

| Setting | Value |
|---|---|
| Model | `ibm/granite-3-3-8b-instruct` |
| Region | `us-south` |
| URL | `https://us-south.ml.cloud.ibm.com` |
| Auth | IAM API Key |

To use a different Granite model, update `model_id` in `AGENT_INSTRUCTIONS`.

---

## Safety & Ethics

- Follows **WHO Safe Messaging Guidelines** for suicide prevention
- Crisis keyword detection with multi-level risk assessment
- No diagnosis, no medication recommendations
- Always encourages professional help
- Session data never persisted to disk (expires after 2 hours)
- All AI output reviewed against safety protocols in system prompt

---

## Disclaimer

> MindBridge AI is a mental wellness support tool and is **NOT** a substitute for licensed mental health care.
> If you or someone you know is in immediate danger, please call emergency services immediately.

---

*Powered by IBM watsonx.ai & Granite Models*
