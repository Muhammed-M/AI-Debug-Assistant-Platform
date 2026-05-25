# 🛠️ AI Debug Assistant Platform

A production-style backend web application that uses **AI to analyze programming bugs** — classifying the error type, estimating difficulty, and recommending learning resources.

Built with **FastAPI + SQLite + Groq (LLaMA 3.3)** and server-side rendered HTML via Jinja2.

---

## 📸 Screenshots

### Login Page
<!-- Add screenshot here -->
![LoginPage](assets/login.png)

### Register Page
<!-- Add screenshot here -->
![RegisterPage](assets/register.png)

### Dashboard
<!-- Add screenshot here -->
![Dashboard](assets/dash.png)

### AI Analysis Result
<!-- Add screenshot here -->
![AIResult](assets/result.png)

---

## ⚙️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend Framework | FastAPI |
| Database | SQLite via SQLAlchemy / SQLModel |
| AI Model | LLaMA 3.3 70B via Groq API |
| Templating | Jinja2 (SSR) |
| Auth | Bcrypt password hashing + signed session cookies |
| Package Manager | uv |

---

## 📁 Project Structure

```
ai-debug-assistant/
├── main.py          # all routes
├── database.py      # DB connection & session
├── models.py        # User & ReviewSession tables
├── ai_service.py    # Groq AI integration
├── utils.py         # auth helpers
├── .env             # API keys (never commit this)
├── database.db      # auto-generated SQLite file
├── static/
│   └── style.css    # all styles
└── templates/
    ├── login.html
    ├── register.html
    └── index.html
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/your-username/ai-debug-assistant.git
cd ai-debug-assistant
```

### 2. Install dependencies
```bash
uv sync
```

### 3. Set up environment variables
Create a `.env` file in the root:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get a free Groq API key at [console.groq.com](https://console.groq.com)

### 4. Run the server
```bash
uv run uvicorn main:app --reload
```

### 5. Open in browser
```
http://127.0.0.1:8000
```

---

## 🔄 How It Works

1. **Register** — create an account (password is hashed with bcrypt)
2. **Login** — server sets a signed session cookie
3. **Submit an issue** — enter your programming language and describe the bug
4. **AI analyzes it** — Groq runs LLaMA 3.3 and returns:
   - **Category** — type of error (e.g. Syntax Error, Logic Error)
   - **Difficulty** — Beginner / Intermediate / Advanced
   - **Recommendation** — learning tip or resource
5. **Results saved** — every session is stored in SQLite linked to your account
6. **Logout** — cookie is cleared, session ends

---

## 🗄️ Database Schema

### `users`
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| username | String | Unique username |
| email | String | Unique email |
| hashed_password | String | Bcrypt hashed |

### `review_sessions`
| Column | Type | Description |
|--------|------|-------------|
| id | Integer | Primary key |
| user_id | FK → users.id | Session owner |
| language | String | Programming language |
| issue_description | Text | The submitted problem |
| ai_category | String | AI error classification |
| ai_difficulty | String | Beginner / Intermediate / Advanced |
| ai_recommendation | Text | AI learning suggestion |
| ai_status | String | SUCCESS / FAILED / PENDING |
| error_message | Text | Filled only on failure |

---

## 🔒 Security Notes

- Passwords are **never stored in plain text** — bcrypt only
- Session cookies are tied to `user.id` server-side
- AI calls are wrapped in `try/except` — a failed API call never crashes the server
- `.env` is excluded from version control via `.gitignore`

---
