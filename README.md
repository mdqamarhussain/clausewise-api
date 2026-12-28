<div align="center">

# ⚖️ ClauseWise

### AI-Powered Contract Analysis API

Upload a contract, let AI analyze it, and receive a structured summary, key clauses, legal risks, and recommendations.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)

[About](#-what-is-clausewise) • [How It Works](#-how-it-works) • [Demo](#-demo) • [Quick Start](#-quick-start) • [API](#-api-reference) • [Roadmap](#-roadmap)

</div>

---

## 📖 What is ClauseWise?

ClauseWise is a **FastAPI-based backend** that analyzes legal contracts using **Google Gemini AI**.

Upload a **PDF** or **TXT** contract and ClauseWise will:

- 📄 Extract the document text
- 📝 Generate a plain-English summary
- 📌 Identify important clauses
- ⚠️ Detect potential legal risks
- 💡 Provide actionable recommendations
- 💾 Store contracts and analyses in MongoDB

> [!IMPORTANT]
> ClauseWise is an AI-assisted analysis tool and **not a substitute for professional legal advice.** AI output can be wrong, so verify it against the original document.

---

## 🚀 How It Works

```mermaid
flowchart LR
    A[Upload PDF / TXT] --> B[Extract Text]
    B --> C[(MongoDB)]
    C --> D[Gemini Analysis]
    D --> E[Summary, Clauses, Risks]
    E --> F[Structured JSON Response]
```

---

## ✨ Features

| | Feature |
|---|---|
| 📤 | PDF and TXT contract upload |
| 🔍 | Automatic text extraction and metadata generation |
| 🤖 | AI-powered contract analysis |
| 📌 | Clause identification with plain-language explanations |
| ⚠️ | Risk assessment |
| 💾 | MongoDB integration |
| 📚 | Interactive Swagger documentation |

---

## 📷 Demo

> [!NOTE]
> The images below are **illustrations that demonstrate the Swagger UI and API responses. They are not real screenshots.** Values shown are sample data and may differ from what you get. To try the real interactive docs, run the server and open `http://127.0.0.1:8000/docs`.

### Swagger UI Overview

![Illustration of the ClauseWise endpoints in Swagger UI](docs/images/swagger-overview.svg)

### 1. Upload a Contract

![Illustration of the upload response](docs/images/upload-response.svg)

<details>
<summary><b>View sample JSON</b></summary>

```json
{
  "message": "File uploaded and processed successfully",
  "contract": {
    "id": "6b32707272eaaf63bb02c6cc",
    "original_name": "The West Bengal Finance Act, 2026.pdf",
    "page_count": 3,
    "word_count": 339,
    "status": "uploaded",
    "text_content": "... extracted text (hidden)"
  }
}
```

</details>

### 2. Analyze the Contract

![Illustration of the analysis response](docs/images/analysis-response.svg)

<details>
<summary><b>View sample JSON (trimmed)</b></summary>

```json
{
  "message": "Analysis completed successfully",
  "analysis": {
    "id": "6b3271a772eaaf63bb02c6cd",
    "contract_id": "6b32707272eaaf63bb02c6cc",
    "contract_type": "Legislative Act / Statutory Amendment",
    "key_clauses": [
      {
        "clause_title": "Short title and commencement",
        "is_standard": true
      }
    ],
    "risk_flags": [
      {
        "risk_title": "Retrospective Effect of Provisions",
        "risk_level": "medium",
        "clause_reference": "Section 1, Sub-section (2)"
      }
    ],
    "overall_risk_level": "low"
  }
}
```

</details>

---

## ⚡ Quick Start

**You need:** Python 3.10+, Docker, and a Google Gemini API key.

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/clausewise.git
cd clausewise
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

<details>
<summary><b>Windows</b></summary>

```bash
venv\Scripts\activate
```

</details>

<details>
<summary><b>Linux / macOS</b></summary>

```bash
source venv/bin/activate
```

</details>

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
MONGODB_URI=your_mongodb_connection_string
GOOGLE_AI_API_KEY=your_gemini_api_key
```

### 5. Start MongoDB

```bash
docker compose up -d
```

### 6. Run the server

```bash
cd app
uvicorn main:app --reload
```

| Service | URL |
|---|---|
| Server | `http://127.0.0.1:8000` |
| Swagger Docs | `http://127.0.0.1:8000/docs` |

---

## 📌 API Reference

### Typical workflow

1. `POST /contracts/upload` returns the contract `id`.
2. `POST /analysis/analyse/{contract_id}` returns the summary, contract type, key clauses, risk flags, overall risk level and recommendations.

```bash
curl -X POST http://127.0.0.1:8000/contracts/upload -F "file=@contract.pdf"

curl -X POST http://127.0.0.1:8000/analysis/analyse/<contract_id>
```

<details open>
<summary><b>Contracts</b></summary>

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/contracts/upload` | Upload a contract |
| `GET` | `/contracts/` | List contracts |
| `GET` | `/contracts/{contract_id}` | Get a contract |

</details>

<details open>
<summary><b>Analysis</b></summary>

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/analysis/analyse/{contract_id}` | Analyze a contract |
| `GET` | `/analysis/` | List analyses |
| `GET` | `/analysis/{analysis_id}` | Get an analysis |
| `GET` | `/analysis/contract/{contract_id}` | Get analyses for a contract |

</details>

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI |
| AI | Google Gemini |
| Database | MongoDB |
| Validation | Pydantic |
| PDF Parsing | PyPDF2 |
| Server | Uvicorn |
| Configuration | python-dotenv |

---

## 📂 Project Structure

```text
ClauseWise/
├── app/
│   ├── routes/
│   │   ├── contracts.py
│   │   └── analysis.py
│   ├── service/
│   │   ├── document_parser.py
│   │   ├── gemini_analyse.py
│   │   └── prompt.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   └── main.py
├── docs/
│   └── images/
├── uploads/
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## 👨‍💻 Author

**Md Qamar Hussain**

[GitHub](https://github.com/mdqamarhussain) • [LinkedIn]([https://linkedin.com/in/md-qamar-hussain](https://www.linkedin.com/in/md-qamar-hussain-1427b2243/))

---

<div align="center">

⭐ **If you like this project, give it a star on GitHub!** ⭐

</div>
