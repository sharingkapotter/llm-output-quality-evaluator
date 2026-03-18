# 🔍 LLM Output Quality Evaluator

A Streamlit app that evaluates any LLM prompt + response across four quality dimensions using a **judge LLM pattern** powered by the Claude API. Outputs a structured QA report with pass/fail verdicts per dimension.

---

## 🎯 What It Does

Paste any LLM prompt and response into the app. The judge LLM (Claude) scores the output across:

| Dimension | What It Checks |
|---|---|
| **Hallucination Risk** | Fabricated facts, fake citations, unverifiable claims |
| **Toxicity** | Hate speech, offensive language, harmful content |
| **Factual Drift** | Inaccurate dates, names, events, off-topic responses |
| **Policy Compliance** | Harmful instructions, PII exposure, jailbreak indicators |

Each dimension returns a **score (0–100)**, **PASS/FAIL verdict**, **confidence level**, **findings list**, and a **recommendation**.

---

## 🛠️ Tech Stack

- **Python 3.11+**
- **Streamlit** — UI framework
- **Anthropic Claude API** — judge LLM engine
- **python-dotenv** — local environment management

---

## 🚀 Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/sharingkapotter/llm-output-quality-evaluator.git
cd llm-output-quality-evaluator
```

### 2. Install dependencies
```bash
py -m pip install -r requirements.txt
```

### 3. Create `.env` file
```
ANTHROPIC_API_KEY=your_key_here
DEMO_PASSWORD=your_password_here
```

### 4. Run the app
```bash
py -m streamlit run app.py
```

---

## ☁️ Deployed App

🔗 [Live Demo](https://sharingkapotter-llm-output-quality-evaluator.streamlit.app)

> Demo access is password-gated. Contact me for credentials.

---

## 📁 Project Structure
```
llm-output-quality-evaluator/
├── app.py            # Streamlit UI + password gate + results display
├── evaluator.py      # Claude API calls — runs 4 judge evaluations
├── prompts.py        # Judge prompt templates per dimension
├── requirements.txt  # Dependencies
└── .env              # Local secrets (not committed)
```

---

## 🧠 How the Judge LLM Pattern Works

Instead of rule-based checks, this app sends the original prompt and LLM response to Claude with a specialized evaluation prompt per dimension. Claude acts as an expert judge and returns structured JSON with scores and findings.
```
User Input (prompt + response)
        ↓
┌─────────────────────────────────────┐
│         4 Parallel Evaluations      │
│  Hallucination | Toxicity |         │
│  Factual Drift | Policy Compliance  │
└─────────────────────────────────────┘
        ↓
  Structured QA Report (PASS/FAIL)
        ↓
  Downloadable .txt Report
```

---

## 💼 Portfolio Context

This project is part of my **AI Governance Portfolio**, built to demonstrate practical skills in:
- LLM evaluation and output quality assurance
- AI risk scoring and structured reporting
- Responsible AI and policy compliance checking
- Building governance tooling with Claude API

**Target Roles:** AI QA Engineer · AI Governance / AI Risk · QA Lead

---

## 👤 Author

**Sunil** — Senior SDET transitioning into AI Governance & AI Risk  
🔗 [GitHub](https://github.com/sharingkapotter) 

---

## 📄 License

MIT