# 🛁 Bath-O-Meter: Full-Stack AI Hygiene Analysis

A production-grade AI application that uses **Vertex AI** to analyze user hygiene from a selfie. This project demonstrates a decoupled architecture, containerization, and serverless deployment on Google Cloud.



---

## 🚀 The Stack
- **Frontend:** React + TypeScript + Vite (Hosted on **Firebase Hosting**)
- **Backend:** FastAPI + Python 3.11 (Hosted on **Google Cloud Run**)
- **AI Brain:** Vertex AI AutoML Image Classification (Custom Model)
- **DevOps:** Docker, Artifact Registry, Google Cloud Build, IAM Service Accounts

---

## 🛠️ Project Structure
```text
/Bath-O-Meter
├── /backend            # FastAPI service + Dockerfile
├── /frontend           # React TypeScript UI
└── /docs               # Documentation & troubleshooting logs