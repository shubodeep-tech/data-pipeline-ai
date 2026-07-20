# AI Data Pipeline for Trending AI Papers

An end-to-end AI-powered data pipeline that automatically crawls trending AI research papers from Hugging Face, extracts structured information using a Large Language Model (Groq), stores the results in PostgreSQL, and exports the processed data as JSON.

---

## Features

- Web scraping using Crawl4AI
- Automatic HTML parsing
- Intelligent text chunking
- AI-powered information extraction using Groq LLM
- Company name extraction
- Duplicate company removal
- PostgreSQL database storage
- JSON export
- Automatic crawler execution when raw HTML is missing
- Logging for every pipeline stage

---

## Project Architecture

```
                +-------------------------+
                | Hugging Face Trending   |
                | Papers Website          |
                +-----------+-------------+
                            |
                            v
                 Crawl4AI Web Crawler
                            |
                            v
                  Raw HTML (papers_raw.html)
                            |
                            v
                    HTML Text Parser
                            |
                            v
                      Text Chunker
                            |
                            v
                  Groq LLM Extraction
                            |
        +-------------------+-------------------+
        |                                       |
        v                                       v
 PostgreSQL Database                     JSON Output
        |
        v
 Duplicate Company Matching
```

---

## Tech Stack

- Python 3.12+
- Crawl4AI
- BeautifulSoup4
- Groq API
- PostgreSQL
- Psycopg2
- JSON
- Logging

---

## Project Structure

```
AI-Data-Pipeline/
│
├── data/
│   ├── raw/
│   │   └── papers_raw.html
│   │
│   └── processed/
│       └── papers_processed.json
│
├── src/
│   ├── crawlers/
│   │   └── papers.py
│   │
│   ├── llm/
│   │   └── groq_router.py
│   │
│   ├── storage/
│   │   └── postgres.py
│   │
│   ├── utils/
│   │   ├── parser.py
│   │   ├── chunker.py
│   │   ├── entity_matcher.py
│   │   └── json_writer.py
│   │
│   └── main.py
│
├── requirements.txt
├── .env
└── README.md
```

---

## Workflow

### Step 1

Crawler downloads the latest Trending Papers page from Hugging Face.

↓

### Step 2

Raw HTML is stored locally.

↓

### Step 3

BeautifulSoup extracts readable text.

↓

### Step 4

Large text is divided into manageable chunks.

↓

### Step 5

Each chunk is processed by the Groq LLM.

↓

### Step 6

The LLM extracts:

- Paper Title
- Company
- Category
- Summary
- Tags

↓

### Step 7

Duplicate companies are removed.

↓

### Step 8

Results are:

- Saved into PostgreSQL
- Exported as JSON

---

## Database Schema

```sql
CREATE TABLE papers(
    id SERIAL PRIMARY KEY,
    title TEXT,
    company TEXT,
    category TEXT,
    summary TEXT
);
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>

cd AI-Data-Pipeline
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate

Mac/Linux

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

---

## Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_api_key
```

---

## PostgreSQL Configuration

Example

```python
dbname="data_pipeline"
user="shubodeepkumardas"
password="postgres"
host="localhost"
port="5432"
```

---

## Running the Project

Run the entire pipeline using a single command:

```bash
python src/main.py
```

If the raw HTML file is missing, the crawler automatically downloads it before continuing.

---

## Output

### PostgreSQL

Each paper is stored as a structured record.

Example:

| Title | Company | Category |
|--------|----------|----------|
| Kairos | Microsoft Research | AI |

---

### JSON

```
data/processed/papers_processed.json
```

Contains:

- Extracted Papers
- Companies
- Categories
- Summaries

---

## Logging

Example

```
INFO | Raw HTML not found. Running crawler...

INFO | HTML Loaded

INFO | HTML Parsed

INFO | Processing Chunk 1

INFO | Processing Chunk 2

INFO | Processed JSON Saved
```

---

## Future Improvements

- Async LLM requests
- Docker support
- FastAPI REST API
- Scheduler (Cron)
- Vector Database Integration
- Semantic Search
- CI/CD Pipeline
- Unit Testing

---

## Author

**Shubodeep Kumar Das**

GitHub:
https://github.com/shubodeep-tech

LinkedIn:
(Add your LinkedIn URL)

Portfolio:
(Add your Portfolio URL)

---

## License

This project is intended for educational and learning purposes.
