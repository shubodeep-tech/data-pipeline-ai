from bs4 import BeautifulSoup


def extract_text(html: str) -> str:
    """
    Convert HTML into clean plain text.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Remove unwanted elements
    for tag in soup(["script", "style", "noscript", "svg", "img", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator="\n", strip=True)

    # Remove duplicate and empty lines
    cleaned = []
    seen = set()

    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue

        if line in seen:
            continue

        seen.add(line)
        cleaned.append(line)

    return "\n".join(cleaned)


if __name__ == "__main__":

    with open("data/raw/papers_raw.html", "r", encoding="utf-8") as f:
        html = f.read()

    text = extract_text(html)

    with open("data/processed/papers_clean.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Extracted {len(text)} characters.")
    print(text[:1000])