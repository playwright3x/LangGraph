<div align="center">

# 🤖 LangGraph Customer Bot

### A lightweight customer-support assistant for billing and general questions

Built with **Streamlit**, **LangGraph**, and **Groq**.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/Workflow-LangGraph-1C3C3C)
![LLM-Groq](https://img.shields.io/badge/LLM-Groq-F55036)

</div>

---

## ✨ What it does

Ask a question in the Streamlit interface. A Groq-powered classifier labels it as
**billing** or **general**, then LangGraph routes it to the matching support node.
The selected category and response are shown in the app.

```text
Your question → Intent classifier → Billing or general support → Answer
```

## 🚀 Get started

### 1. Set up Python dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. Configure your Groq API key

Create a `.env` file in the project root:

```dotenv
GROQ_API_KEY=your_groq_api_key
```

Keep this key private. The `.env` file is excluded by `.gitignore`.

### 3. Run the app

```bash
streamlit run app.py
```

## 🧭 Project layout

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit chat interface |
| `graph.py` | LangGraph workflow and conditional routing |
| `state.py` | Shared graph state |
| `llm.py` | Groq chat model and environment configuration |
| `nodes/classifier.py` | Classifies the question as billing or general |
| `nodes/billing.py` | Billing support response |
| `nodes/general.py` | General support response |
| `nodes/response.py` | Response formatting node |
| `tests/test_graph.py` | Graph test |
| `Jenkinsfile` | Jenkins install-and-test pipeline |

## 🧪 Tests

Run the test suite with:

```bash
python -m pytest -v tests/
```

The graph test invokes the classifier, so it requires a valid `GROQ_API_KEY`.

## 🛠️ Jenkins

The included `Jenkinsfile` installs `requirements.txt` and runs the tests.
Before using it, replace the example Git URL in the checkout stage with your
repository URL and ensure the Jenkins agent has Python and pip installed.
