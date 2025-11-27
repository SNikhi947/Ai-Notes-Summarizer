# 🧠 AI Summarizer - Full Stack Application

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.95%2B-009688)
![React](https://img.shields.io/badge/React-18-61DAFB)
![Model](https://img.shields.io/badge/Model-DistilBART-orange)

A **production-grade Full Stack Web Application** that leverages Artificial Intelligence to generate concise summaries from raw text, documents, and audio files. Built with a stunning **Glassmorphism UI** and a high-performance **FastAPI** backend powered by the **DistilBART** transformer model.



## ✨ Key Features

* **📝 Text Summarization:** Instant summarization of pasted text using the pre-trained `sshleifer/distilbart-cnn-12-6` model.
* **📂 Document Parsing:** Support for uploading **PDF** and **DOCX** files. The system extracts text and generates context-aware summaries.
* **🎙️ Audio Summarization:** Upload audio files (MP3/WAV). Utilizes Speech-to-Text (STT) transcription before feeding the text to the summarization model.
* **🎨 Glassmorphism UI:** A modern, visually appealing, frosted-glass aesthetic built for a premium user experience.
* **⚡ High Performance:** Asynchronous non-blocking architecture using FastAPI for efficient concurrent request handling.
* **🐳 Dockerized:** Ready for containerized deployment across various cloud environments.

---

## 🛠️ Tech Stack

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Backend** | **FastAPI**, Uvicorn | High-speed API and Request Handling |
| **ML Engine** | PyTorch, Hugging Face **Transformers** | Model Loading and Inference |
| **AI Model** | **DistilBART** (CNN-12-6) | Text-to-Text Summarization |
| **Frontend** | **React.js** (or Next.js) | User Interface Development |
| **Styling** | **Tailwind CSS** | Utility-first styling for Glassmorphism UI |

---

## 🏗️ Architecture

The application employs a decoupled client-server architecture, ensuring scalability and maintainability.


[Image of full stack web application architecture diagram]


1.  **Client (React UI):** Sends requests (text/files) to the API.
2.  **API Gateway (FastAPI):** Receives the request, handles routing, authentication (optional), and validation.
3.  **Preprocessing Layer:** Uses libraries to extract text from documents (PDF/DOCX) or audio (STT).
4.  **Inference Layer:** The preprocessed text is tokenized and passed to the DistilBART model for summarization.
5.  **Response:** The generated summary is returned to the UI.

---

## 🚀 Getting Started

### Prerequisites
* Python 3.9+
* Node.js 16+
* Docker (Optional, for containerized deployment)

### 1. Clone the Repository
```bash
git clone [https://github.com/your-username/ai-summarizer.git](https://github.com/your-username/ai-summarizer.git)
cd ai-summarizer
cd backend
python -m venv venv
source venv/bin/activate  # Use `venv\Scripts\activate` on Windows
pip install -r requirements.txt
# Backend server configuration
PORT=8000
ALLOWED_ORIGINS=http://localhost:3000

# Model configuration
MODEL_NAME=sshleifer/distilbart-cnn-12-6
MAX_TOKENS=1024
