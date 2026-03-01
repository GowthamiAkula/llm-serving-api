# 🚀 LLM Serving API (FastAPI + HuggingFace + Docker)

A production-ready LLM inference API built using:

- FastAPI
- HuggingFace Transformers
- PyTorch (CPU)
- Docker (multi-stage build)
- Docker Compose
- API Key authentication

---

# 📂 Project Structure

```

llm-serving-api/
│
├── app/
│   ├── main.py        # FastAPI application
│   ├── model.py       # Model loading & inference logic
│   └── auth.py        # API key validation
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md

````

---

# ⚙️ Setup Instructions

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/GowthamiAkula/llm-serving-api.git
cd llm-serving-api
````

---

## 2️⃣ Create `.env` File

Create a file named `.env` in the project root:

```
API_KEY=supersecret123
```

⚠️ Do NOT commit `.env` to GitHub.
Add this to `.gitignore`:

```
.env
```

---

# 🐳 Running with Docker (Recommended)

## Build the Image

```bash
docker build -t llm-api:2.0 .
```

---

## Run Using Docker Compose

```bash
docker compose up -d
```

---

## Verify Container is Running

```bash
docker ps
```

Expected output:

```
llm-api-container   Up   0.0.0.0:8000->8000/tcp
```

---

# 🔎 API Documentation

## 🔹 Health Check

**GET** `/health`

```bash
curl http://localhost:8000/health
```

Response:

```json
{
  "status": "ok"
}
```

---

## 🔹 Generate Text

**POST** `/generate`

### Headers

```
Content-Type: application/json
x-api-key: YOUR_API_KEY
```

### Request Body

```json
{
  "prompt": "The future of AI is",
  "max_new_tokens": 30,
  "temperature": 0.7
}
```

---

## 🔹 Example curl Command

```bash
curl -X POST http://localhost:8000/generate \
-H "Content-Type: application/json" \
-H "x-api-key: supersecret123" \
-d '{"prompt":"The future of AI is","max_new_tokens":30,"temperature":0.7}'
```

Example Response:

```json
{
  "prompt": "The future of AI is",
  "generated_text": "The future of AI is rapidly evolving...",
  "max_new_tokens": 30,
  "temperature": 0.7
}
```

---

# 🧠 Architecture Overview

```
Client
  ↓
FastAPI (main.py)
  ↓
API Key Validation (auth.py)
  ↓
Model Loader (model.py)
  ↓
HuggingFace Transformers
  ↓
PyTorch (CPU)
```

---

# 🔥 Concurrency Handling

* Tested with multiple concurrent requests
* No crashes under 5–10 parallel calls
* Stable Docker container runtime
* Model loaded once and reused

---

# ⚡ Performance Notes

* First request loads model into memory (may take 30–60 seconds)
* Subsequent requests respond quickly
* CPU-only PyTorch build
* Pre-downloaded model during Docker build

---

# 🛡 Security

* API key required for `/generate`
* Environment variables via `.env`
* `.env` excluded from version control
* Dockerized isolated runtime

---
