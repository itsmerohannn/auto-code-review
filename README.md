# Automated Code Review System

An intelligent automated code review platform that performs **semantic-aware analysis**, **duplicate detection**, and **static code quality assessment** through an interactive web dashboard and REST API.

Designed to demonstrate modern software engineering practices including AST analysis, vector similarity, and scalable FastAPI services.

---

## Demo
Dashboard Preview

## Key Features

* AST-based structural parsing
* Semantic duplicate function detection
* TF-IDF + cosine similarity analysis
* Static code analysis using `pylint`
* FastAPI high-performance backend
* Interactive HTML dashboard
* Diff-aware incremental review (Git-style)
* Modular and extensible architecture
* Optional CLI reviewer support

---

## System Architecture

```text
Code Input
   ↓
AST Parsing
   ↓
Semantic Deduplication
   ↓
Static Analysis (pylint)
   ↓
Feedback Generation
   ↓
Dashboard / API Response
```

---

## Project Structure

```text
auto-code-review/
│
├── app/
│   ├── api.py
│   ├── compressor.py
│   ├── embedding_dedup.py
│   ├── feedback.py
│   ├── git_diff.py
│   ├── ingest.py
│   ├── llm_review.py
│   ├── parser.py
│   ├── static_review.py
│   └── ai_improver.py
│
├── templates/
│   └── index.html
│
├── tests/
├── run.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## INSTALLATION

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/auto-code-review.git
cd auto-code-review
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

##  Running the Application

### Start the FastAPI server

```bash
python run.py
```

### Open the dashboard

```text
http://127.0.0.1:8000/dashboard
```

---

## Example Capabilities

The system can:

* Detect semantically similar functions
* Identify unsafe patterns (e.g., `eval`)
* Perform automated static analysis
* Generate structured review reports
* Review only changed code (diff mode)

---

## API Endpoints

### Health Check

```
GET /
```

### File Review

```
POST /review/
```

Upload a Python file for full analysis.

### Diff Review

```
POST /review-diff/
```

Upload old and new files for incremental review.

---

## Technologies Used

* **Python 3.10+**
* **FastAPI**
* **scikit-learn**
* **TF-IDF Vectorization**
* **Cosine Similarity**
* **Python AST**
* **Jinja2**
* **pylint**

---

## Current Limitations

* Semantic detection uses TF-IDF (not deep code embeddings)
* Python-only support (currently)
* AI auto-fix is stubbed (planned)

---

## Future Enhancements

* AI-powered code improvement
* CodeBERT / transformer embeddings
* Multi-language support
* Security severity scoring
* CI/CD integration
* Advanced metrics dashboard

---

## Author

**Vamsi Rohan Tamadala**

Computer Science Engineering Student
GITAM University

---

## License

This project is licensed under the MIT License.
