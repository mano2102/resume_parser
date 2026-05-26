# AI Recruitment Intelligence Platform

![Recruitment Intelligence Platform](image.png)

An end-to-end AI recruitment platform built to automate resume parsing, ATS scoring, semantic candidate-job matching, interview question generation, and candidate ranking.

---

## 🚀 What This Project Does

- Ingests resumes and job descriptions
- Extracts skills, experience, education, and entities
- Computes semantic similarity using embeddings
- Generates ATS fit scores and candidate rankings
- Produces AI-driven interview questions
- Stores results in PostgreSQL and a vector database

---

## 🧠 Core Capabilities

- Resume Upload & Processing
- PDF Resume Parsing
- Skill Extraction & Resume Cleaning
- Semantic Resume-to-Job Matching
- ATS Scoring & Candidate Ranking
- AI Interview Question Generation
- Recruiter Dashboard Support
- Role-Based Authentication & Authorization

---

## 🛠️ Tech Stack

### Frontend
- React
- Tailwind CSS
- Axios
- React Query

### Backend
- Java 21
- Spring Boot
- Spring Security
- Spring Cloud Gateway
- JWT Authentication
- Hibernate / JPA

### ML Service
- FastAPI
- Scikit-learn
- HuggingFace Transformers
- Sentence Transformers
- spaCy
- Pandas
- NumPy

### Data Infrastructure
- PostgreSQL
- Redis
- Qdrant / ChromaDB

### DevOps & Monitoring
- Docker
- Docker Compose
- GitHub Actions
- Nginx
- Prometheus
- Grafana

---

## 📂 Project Layout

```text
ai-recruitment-platform/
├── frontend-react/
├── springboot-services/
│   ├── api-gateway/
│   ├── auth-service/
│   ├── resume-service/
│   ├── job-service/
│   ├── interview-service/
│   └── notification-service/
├── ml-service/
│   ├── app/
│   │   ├── api/
│   │   ├── preprocessing/
│   │   ├── embeddings/
│   │   ├── ranking/
│   │   ├── ats_engine/
│   │   ├── models/
│   │   └── utils/
│   ├── notebooks/
│   └── requirements.txt
├── workers/
├── infrastructure/
│   ├── docker/
│   ├── kubernetes/
│   ├── monitoring/
│   └── nginx/
├── datasets/
├── docs/
├── docker-compose.yml
└── README.md
```

---

## 🔧 Architecture Overview

The platform uses a microservices architecture with:

- React frontend
- Spring Boot API gateway
- Resume, job, interview, and auth services
- FastAPI ML scoring service
- Vector database for similarity search
- PostgreSQL and Redis for storage and caching

---

## ⚙️ Workflow

1. Recruiter uploads a resume
2. Resume stored in object storage
3. Processing is queued
4. Worker processes PDF
5. Text extraction starts
6. NLP preprocessing runs
7. Embeddings are generated
8. ATS score and ranking are calculated
9. Results are persisted in PostgreSQL and vector DB

---

## 🔥 ATS Scoring Factors

- Skills Match
- Experience Match
- Education Match
- Semantic Similarity
- Keyword Density
- Domain Relevance

---

## 🧪 ML Pipeline

### Step 1 — Text Extraction
- PyMuPDF
- pdfplumber

### Step 2 — NLP Preprocessing
- Stopword removal
- Lemmatization
- Tokenization
- Skill extraction
- spaCy, NLTK

### Step 3 — Embedding Generation
- Model: `all-MiniLM-L6-v2`
- Sentence Transformers

---

## 🚀 Installation

```bash
git clone https://github.com/your-username/ai-recruitment-platform.git
cd ai-recruitment-platform
```

### Python ML Service

```bash
cd ml-service
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Spring Boot Services

```bash
cd springboot-services
mvn clean install
```

### Frontend

```bash
cd frontend-react
npm install
npm run dev
```

---

## 🌐 Environment Variables

### Spring Boot
- `SPRING_DATASOURCE_URL`
- `SPRING_DATASOURCE_USERNAME`
- `SPRING_DATASOURCE_PASSWORD`
- `JWT_SECRET`
- `REDIS_HOST`
- `QDRANT_HOST`

### Python ML Service
- `OPENAI_API_KEY`
- `POSTGRES_URL`
- `REDIS_URL`
- `QDRANT_URL`

---

## 🎯 Why This Project Matters

This repository demonstrates a production-ready ML and NLP system for hiring automation with semantic search, ATS scoring, and end-to-end orchestration across frontend, backend, and ML services.
