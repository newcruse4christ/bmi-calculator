# bmi-calculator

A FastAPI BMI calculator with a lightweight HTML frontend.

## Features
- REST API for BMI calculation
- BMI classification output
- Simple frontend served from the backend
- Render deployment configuration included

## Local development

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 in the browser.

## Render deployment

1. Push this project to GitHub.
2. In Render, create a new Web Service.
3. Connect the repository.
4. Use the default Python environment.
5. Render will use the included configuration from [render.yaml](render.yaml) or [Procfile](Procfile).

## API endpoint

POST /api/bmi

Request body:

```json
{
  "weight_kg": 70,
  "height_cm": 175
}
```

Response:

```json
{
  "bmi": 22.86,
  "category": "Healthy weight",
  "weight_kg": 70.0,
  "height_cm": 175.0
}
```