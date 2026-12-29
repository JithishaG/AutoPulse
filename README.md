
# AutoPulse – Daily Automotive Intelligence Agent

AutoPulse is an AI-powered daily automotive intelligence agent that collects the latest news from multiple automotive and electric vehicle sources, generates concise industry highlights, identifies supported industry trends, and suggests social media content ideas.

## Project Overview

AutoPulse automates the process of gathering and understanding automotive industry updates using RSS feeds and a locally running AI model.

## Features

- Collects news from five automotive RSS sources.
- Filters articles relevant to the automotive and EV industry.
- Removes duplicate articles.
- Selects diverse articles from different sources.
- Generates five important news highlights.
- Identifies industry trends when sufficient supporting evidence exists.
- Validates original article links.
- Checks digest structure and quality.
- Generates three social media content ideas.
- Removes Markdown heading and emphasis symbols from the final digest.
- Saves daily reports and maintains an archive.

## News Sources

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
│   ├── AutoPulse_Digest_DATE.md
│   └── archive/
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Jithisha_G/AutoPulse.git
cd AutoPulse
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install and Start Ollama

Install Ollama and download the required model:

```bash
ollama pull qwen2.5:3b
```

Ensure Ollama is running before executing AutoPulse.

### 6. Run the Application

```bash
python main.py
```

## Output

AutoPulse generates a daily industry digest containing:

- Important automotive and EV news highlights.
- Industry trends supported by available articles.
- Social media content ideas.

Reports are saved in the output directory, with additional copies maintained in the archive directory.

## Accuracy and Validation

AutoPulse includes validation mechanisms to improve the reliability of generated reports:

- Source links are checked against collected article URLs.
- Duplicate and repetitive news articles are filtered.
- Digest structure is checked.
- Industry trends with insufficient supporting article evidence are excluded.

Trend validation uses article-title keyword similarity as a conservative heuristic. It does not independently establish factual relationships.

## Future Enhancements

- Automated daily scheduling.
- Email delivery of daily digests.
- Interactive dashboard.
- Sentiment analysis of automotive news.
- Advanced topic clustering.
- Historical trend analysis.

## Author

Jithisha G.

B.Tech – Artificial Intelligence and Data Science

## Project Purpose

Built to explore AI-powered news aggregation, natural language processing, information validation, and automated industry intelligence.
