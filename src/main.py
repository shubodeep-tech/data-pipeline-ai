from utils.logger import logger
from storage.postgres import PostgresDB

from utils.parser import extract_text
from extractor.chunker import chunk_text
from extractor.llm_router import extract_information
from resolver.entity_matcher import remove_duplicates
from storage.json_writer import save_json

RAW_FILE = "data/raw/papers_raw.html"
OUTPUT_FILE = "data/processed/papers_processed.json"


def main():

    # Step 1: Read HTML
    with open(RAW_FILE, "r", encoding="utf-8") as f:
        html = f.read()

    logger.info("HTML Loaded")

    # Step 2: Parse HTML
    text = extract_text(html)

    logger.info("HTML Parsed")

    # Step 3: Chunk text
    chunks = chunk_text(text)

    print(f"Total Chunks: {len(chunks)}")

    # Step 3.5: Initialize PostgreSQL
    db = PostgresDB()
    db.create_table()

    results = []

    # Step 4: Extract information using Groq
    for index, chunk in enumerate(chunks):

        logger.info(f"Processing Chunk {index + 1}")

        result = extract_information(chunk)

        print(result)

        results.append(result)

        # Save each valid record into PostgreSQL
        if isinstance(result, dict) and "error" not in result:
            db.insert_record(result)

    # Step 5: Remove duplicate companies
    companies = []

    for item in results:

        if isinstance(item, dict):

            company = item.get("company")

            if company:
                companies.append(company)

    unique_companies = remove_duplicates(companies)

    logger.info(f"Unique Companies: {unique_companies}")

    final_output = {
        "companies": unique_companies,
        "results": results
    }

    # Step 6: Save JSON
    save_json(final_output, OUTPUT_FILE)

    logger.info("Processed JSON Saved")

    # Step 7: Close PostgreSQL connection
    db.close()


if __name__ == "__main__":
    main()