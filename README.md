# 🏦 DS4 Banking System

A full-stack demo of a digital bank, with a customer dashboard and an admin dashboard.

> **Demo only.** DS4 Bank is fictional and holds no real money. Use made-up details, never a real Aadhaar number, password or PIN.

## 🌐 Project Links

- 💻 **GitHub Repository:** https://github.com/karakaladeepakreddy-svg/Banking-System

## ✨ Features

**Customers**
- Register and log in with an email address or mobile number
- Send money by mobile number or UPI ID, recharge, pay bills and pay by QR, each confirmed with a UPI PIN
- Cards, savings, investments and insurance
- Credit score, EMI calculator and loan applications
- Chat with the bank's admin
- Light and dark mode on the homepage

**Admins**
- Live statistics and recent activity
- Block and unblock users
- Approve or reject loans
- View transactions, reply to chats and generate reports

## 🛠️ Tech Stack

| Part | Built with |
|---|---|
| Frontend | React 18, React Router, Axios, Recharts |
| Backend | FastAPI, SQLAlchemy, Pydantic |
| Database | SQLite |
| Security | JWT login tokens, bcrypt password and PIN hashing |
| Optional services | Celery, Redis, Prometheus, Grafana, Elasticsearch, Logstash, Kibana |

## 🚀 Run It Locally

You need Python 3.11 or newer and Node.js 18 or newer. These commands are for Windows PowerShell.

**1. Backend** (http://localhost:8000, API docs at `/docs`)

```powershell
cd backend
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements-web.txt
copy .env.example .env
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

**2. Frontend** (http://localhost:3000), in a second terminal

```powershell
cd BankingSystem
npm install
npm start
```

The local admin login comes from `backend/.env`. Change those values before you put the app anywhere public.

## ☁️ Deploy on Render

`render.yaml` builds the root `Dockerfile`, which serves the website and the API from one address. Render generates `SECRET_KEY`, `ADMIN_PASSWORD` and `ADMIN_CODE`; find them on the service's **Environment** page.

On the free plan the SQLite database is cleared whenever the service restarts or sleeps, so accounts do not last.

## 📁 Project Structure

```
├── BankingSystem/          # React frontend
│   ├── public/             # Logos and index.html
│   ├── src/
│   │   ├── components/     # Homepage, dashboards, loans, savings, investments, chat
│   │   ├── context/        # Login and theme state
│   │   └── services/       # API client
│   ├── *.html, *-script.js, *-styles.css   # Earlier static version of the pages
│   └── Dockerfile
├── backend/                # FastAPI backend
│   ├── app/
│   │   ├── api/            # Auth, users, transactions, services, loans, chat, admin
│   │   ├── core/           # Settings and security
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   └── worker.py       # Optional Celery tasks
│   ├── migrate_*.py        # Upgrades for older databases
│   ├── requirements.txt    # Everything, including the optional services
│   └── requirements-web.txt # Only what the website needs
├── Dockerfile              # Single image used by Render
├── docker-compose.yml      # Optional local setup with monitoring
├── render.yaml
└── START_WEBSITE.md        # Quick start commands
```
