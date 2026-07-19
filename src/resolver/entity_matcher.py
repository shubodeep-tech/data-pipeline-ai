from rapidfuzz import fuzz


def normalize_name(name: str) -> str:
    """
    Normalize company/entity names.
    """

    name = name.lower()

    name = name.replace("inc.", "")
    name = name.replace("inc", "")
    name = name.replace("llc", "")
    name = name.replace("ltd", "")
    name = name.replace(".", "")
    name = name.strip()

    return name


def remove_duplicates(names, threshold=90):
    """
    Merge similar company names.
    """

    unique = []

    for name in names:

        normalized = normalize_name(name)

        duplicate = False

        for existing in unique:

            score = fuzz.ratio(
                normalized,
                normalize_name(existing)
            )

            if score >= threshold:
                duplicate = True
                break

        if not duplicate:
            unique.append(name)

    return unique


if __name__ == "__main__":

    companies = [
        "OpenAI",
        "Open AI",
        "OpenAI Inc.",
        "Google",
        "Google LLC",
        "Meta",
        "Meta Inc."
    ]

    result = remove_duplicates(companies)

    print(result)
    