# HireTest AI

An **AI‑powered job portal** with an integrated **automated testing platform** built with:

- **Frontend** – React, Vite, TypeScript, TailwindCSS
- **Backend** – Python Flask, Flask‑SocketIO, MongoDB Atlas
- **Testing** – Playwright + Pytest (Python) with real‑browser execution
- **AI analysis** – placeholder for Gemini / custom LLM (optional)

## Quick start (local development)

```bash
# Clone the repo (or copy the generated folder)
git clone <repo‑url>
cd HireTest-AI

# Copy example env and fill in secrets
cp .env.example .env   # edit as needed

# Start services with Docker Compose (MongoDB, backend, frontend)
docker compose up --build
```

- Frontend: <http://localhost:3000>
- Backend API: <http://localhost:5000>

## Run the test suite

```bash
cd testing
pip install -r requirements.txt
playwright install   # installs browsers
pytest
```

## Project structure

```
HireTest-AI/
├─ backend/
│   ├─ app/
│   │   ├─ __init__.py
│   │   ├─ auth.py
│   │   ├─ socket.py
│   │   └─ routes/
│   │       ├─ jobs.py
│   │       └─ students.py
│   ├─ requirements.txt
│   ├─ Dockerfile
│   └─ run.py
├─ frontend/
│   ├─ src/
│   │   ├─ components/
│   │   │   └─ Navbar.tsx
│   │   ├─ App.tsx
│   │   └─ main.tsx
│   ├─ vite.config.ts
│   ├─ tailwind.config.cjs
│   ├─ tsconfig.json
│   └─ index.html
├─ testing/
│   ├─ tests/
│   │   └─ test_student_flow.py
│   ├─ playwright.config.ts
│   └─ requirements.txt
├─ .env.example
├─ .gitignore
├─ docker-compose.yml
└─ README.md
```

## Next steps

1. Implement full student/recruiter/admin UI.
2. Add JWT middleware, role‑based checks.
3. Build the real‑time testing dashboard (SocketIO).
4. Hook an LLM for bug analysis (optional).
5. Deploy Frontend to Vercel & Backend to Render.

---

*This repository is a scaffold – you can extend each part to meet the full specification.*