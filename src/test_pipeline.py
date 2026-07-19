from utils.parser import extract_text
from extractor.chunker import chunk_text
from extractor.llm_router import extract_information

with open("data/raw/papers_raw.html", "r", encoding="utf-8") as f:
    html = f.read()

text = extract_text(html)

chunks = chunk_text(text)

print(f"Total Chunks: {len(chunks)}")

result = extract_information(chunks[0])

print(result)