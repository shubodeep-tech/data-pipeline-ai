from bs4 import BeautifulSoup


def extract_text(html: str) -> str:
    """
    Convert HTML into plain text.
    """

    soup = BeautifulSoup(html, "html.parser")

    # Remove unwanted tags
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator="\n")

    # Remove empty lines
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    return "\n".join(lines)


if __name__ == "__main__":

    with open("data/raw/papers_raw.html", "r", encoding="utf-8") as f:
        html = f.read()

    text = extract_text(html)

    print(text[:1000])