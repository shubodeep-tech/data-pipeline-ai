# Intelligent Data Pipeline

## Overview

Intelligent Data Pipeline is a Python-based data ingestion pipeline that extracts AI research information from web sources, processes raw HTML using Large Language Models (LLMs), resolves duplicate entities, enriches extracted data, and stores the structured results in JSON and PostgreSQL.

The project demonstrates production-oriented concepts such as intelligent chunking, retry handling, entity resolution, structured extraction, logging, and scalable pipeline architecture.

---

## Features

- AI research paper crawling
- HTML parsing and text extraction
- Intelligent text chunking
- LLM-powered structured information extraction (Groq Llama 3)
- Entity deduplication using RapidFuzz
- GitHub repository enrichment
- PostgreSQL storage
- JSON export
- Retry mechanism for API failures
- Centralized logging

---

## Project Structure

```
Data Pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│
├── src/
│   ├── crawlers/
│   ├── extractor/
│   ├── resolver/
│   ├── storage/
│   ├── utils/
│   ├── main.py
│   └── test_pipeline.py
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python 3
- BeautifulSoup
- Requests
- Groq API
- PostgreSQL
- psycopg2
- RapidFuzz
- dotenv

---

## Installation

Clone the repository

```bash
git clone https://github.com/shubodeep-tech/data-pipeline-ai.git
```

Go inside the project

```bash
cd data-pipeline-ai
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```
GROQ_API_KEY=your_api_key
```

---

## Running the Project

```bash
python src/main.py
```

---

## Pipeline Flow

```
Crawler
      ↓
Raw HTML
      ↓
Parser
      ↓
Chunking
      ↓
Groq LLM Extraction
      ↓
Entity Resolution
      ↓
GitHub Enrichment
      ↓
PostgreSQL
      ↓
JSON Output
```

---

## Output

The pipeline generates:

- Structured JSON
- PostgreSQL records
- Processing logs

---

## Future Improvements

- Async Crawlers
- Multi-LLM fallback
- Better entity resolution
- More data sources
- Docker deployment

---

## Author

**Shubodeep Das**
