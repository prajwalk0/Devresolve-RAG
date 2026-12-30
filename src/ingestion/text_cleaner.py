
from collections import Counter


# identifying recurring header
def identify_recurring_headers(pages):
    headers = []
    for page in pages:
        # page content
        page_content = page["content"]
        lines = page_content.splitlines()
        if not lines:
            continue
        headers.append(lines[0].strip())
    header_counts = Counter(headers)

    recurring_headers = {
        header
        for header,frequency in header_counts.items()
        if frequency > 1
    }

    return recurring_headers

# Removing header footers
def remove_headers_footers(text, recurring_headers):
    lines = text.splitlines()
    printed_page = None
    if not lines:
        return None, ""

    if lines[0].strip() in recurring_headers:
        lines = lines[1:]

    if lines and lines[-1].strip().isdigit():
        printed_page = int(lines[-1].strip())
        lines = lines[:-1]

    cleaned_text = "\n".join(lines)
    return printed_page, cleaned_text

# normalize whitespace 
def normalize_whitespace(text):
    lines = text.splitlines()

    normalized_content = [
        line.rstrip()
        for line in lines
    ]

    return "\n".join(normalized_content)

# Implement clean pages
def clean_pages(pages):
    cleaned_pages =[]
    recurring_headers = identify_recurring_headers(pages)
    for page in pages:
        printed_page, cleaned_text = remove_headers_footers(page["content"], recurring_headers)
        cleaned_lines = normalize_whitespace(cleaned_text)
        new_metadata = page["metadata"].copy()
        new_metadata["printed_page"] = printed_page
        cleaned_pages.append({
            "content" : cleaned_lines,
            "metadata" : new_metadata
        }) 
    return cleaned_pages



if __name__ == "__main__":
    from pathlib import Path
    from pdf_loader import load_pdf

    pdf_path = Path("data/raw/postgresql-17.pdf")

    target_chapters = (
        "Chapter 19.",
        "Chapter 20.",
        "Chapter 21."
    )

    # Load PDF
    extracted_pages = load_pdf(pdf_path, target_chapters)

    # Clean extracted pages
    cleaned_pages = clean_pages(extracted_pages)

    # Validate results
    print("Total extracted pages:", len(extracted_pages))
    print("Total cleaned pages:", len(cleaned_pages))

    print("First page metadata:", cleaned_pages[0]["metadata"])
    print("Last page metadata:", cleaned_pages[-1]["metadata"])

    print("Sample cleaned content:")
    print(cleaned_pages[1]["content"][:500])

    # Validate page count
    assert len(extracted_pages) == len(cleaned_pages) == 120

    # Validate cleaned content and metadata
    for page in cleaned_pages:
        assert page["content"].strip()
        assert page["metadata"]["printed_page"] is not None
        assert all(
            line == line.rstrip()
            for line in page["content"].splitlines()
        )

    print("All preprocessing checks passed!")