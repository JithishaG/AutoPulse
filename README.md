# AutoPulse – Daily Automotive Intelligence Agent

## Overview

AutoPulse is a Python-based AI-powered automotive intelligence agent that automatically collects the latest automotive and electric vehicle (EV) news, analyzes the articles using a locally running Large Language Model (LLM), and generates a daily industry digest.

It helps users stay updated on important automotive developments, emerging industry trends, and social media content opportunities.

## Features

- Collects automotive news from multiple RSS feeds.
- Removes duplicate articles.
- Filters relevant automotive and EV news.
- Uses AI to generate five important news highlights.
- Identifies industry trends only when sufficient supporting articles are available.
- Generates three social media content ideas.
- Validates article source links.
- Performs basic digest quality checks.
- Saves daily reports automatically.
- Maintains an archive of previously generated digests.

## News Sources

AutoPulse collects news from the following sources:

1. Electrek
2. Green Car Reports
3. InsideEVs
4. Automotive News
5. CleanTechnica

## Technology Stack

- Python
- Ollama
- Qwen 2.5 (3B)
- Feedparser
- Requests
- Regular Expressions
- RSS Feeds

## Project Structure

```text
AutoPulse/
│
├── src/
│   ├── __init__.py
│   ├── news_collector.py
│   └── summarizer.py
│
├── output/
│   ├── AutoPulse_Digest_YYYY-MM-DD.md
│   └── archive/
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/JithishaG/AutoPulse.git
cd AutoPulse
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install the AI model

Make sure Ollama is installed and running.

```bash
ollama pull qwen2.5:3b
```

### 6. Run AutoPulse

```bash
python main.py
```

## Output

After execution, AutoPulse generates a daily digest containing:

- Five important automotive news highlights.
- Verified article source links.
- Supported industry trends, when sufficient evidence is available.
- Three social media content ideas.

Generated reports are saved in the `output/` directory, with additional copies maintained in `output/archive/`.

## Accuracy and Validation

AutoPulse includes validation mechanisms to improve the reliability of generated content:

- Duplicate article filtering.
- Source link verification.
- News relevance filtering.
- Trend evidence checking.
- Digest structure and quality validation.

Unsupported industry trends are excluded when sufficient supporting evidence is unavailable.

## Future Enhancements

- Automated daily scheduling.
- Email delivery of daily digests.
- Interactive dashboard.
- Sentiment analysis of automotive news.
- Advanced industry trend analysis.
- Historical trend comparison.

## Author

Jithisha G.  
B.Tech – Artificial Intelligence and Data Science

GitHub: https://github.com/JithishaG

---

AutoPulse – Turning automotive news into daily intelligence.