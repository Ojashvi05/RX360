# RX360

AI-assisted healthcare platform: symptom prediction, a health chat assistant, appointment booking,
prescription management and encrypted electronic health records.

**Stack:** React (Vite) · Flask · Firebase Auth + Firestore · OpenAI GPT with Google Gemini fallback · scikit-learn

```
frontend/            React SPA (talks to Flask via /api, signs in with Firebase Auth)
backend/
  app.py             Flask app factory
  auth.py            Firebase ID-token verification + role checks
  routes/            symptoms, chat, appointments, prescriptions, records
  services/          llm.py (GPT -> Gemini fallback), ml_symptoms.py, crypto.py
  ml/train.py        trains the symptom classifier (synthetic demo data)
firestore.rules      deny-by-default; all clinical data goes through the API
```

## Setup

1. **Firebase:** create a project, enable *Email/Password* auth and *Firestore*. Download a service-account key to `backend/serviceAccountKey.json`. Deploy `firestore.rules` and `firestore.indexes.json` (`firebase deploy --only firestore`).
2. **Backend**
   ```bash
   cd backend
   python -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env        # add API keys + EHR_ENCRYPTION_KEY
   python -m ml.train          # creates ml/model.joblib
   python app.py               # http://localhost:5000
   ```
3. **Frontend**
   ```bash
   cd frontend
   cp .env.example .env        # Firebase web config
   npm install && npm run dev  # http://localhost:5173
   ```
4. **Roles:** sign up in the UI, then `python set_role.py you@example.com doctor`. Re-login to refresh claims.

## API

| Method | Path | Role | Purpose |
|---|---|---|---|
| GET | `/api/symptoms` | public | Symptom vocabulary |
| POST | `/api/symptoms/predict` | any | ML prediction + LLM explanation, saved to history |
| POST | `/api/chat` | any | Health assistant (GPT, falls back to Gemini) |
| GET/POST | `/api/appointments` | any / patient | List / book (transactional double-booking guard) |
| PATCH | `/api/appointments/<id>` | participant | Cancel; doctors can complete |
| GET/POST | `/api/prescriptions` | any / doctor | List / issue |
| GET/POST | `/api/records/<patientId>` | patient or treating doctor | Fernet-encrypted notes, audit-logged |

## Notes

- The classifier is trained on a **small synthetic knowledge base** for demo purposes. Swap `KNOWLEDGE` in `ml/train.py` for a real, clinically validated dataset before any real use.
- Outputs are informational, not diagnoses. This scaffold is not HIPAA/GDPR-certified; do a security and compliance review before handling real patient data.
- Ideas to extend: doctor availability slots, notifications, prescription PDF export, rate limiting (`flask-limiter`), tests.
