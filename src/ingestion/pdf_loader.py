import pymupdf
from pathlib import Path


# Extract chapter titles and starting pages
def extract_chapters(doc):
    chapters = []
    toc = doc.get_toc()

    for level, title, page_number in toc:
        # Normalize whitespace
        title = " ".join(title.split())

        if level == 2 and title.startswith("Chapter"):
            chapters.append({
                "title": title,
                "start_page": page_number
            })

    return chapters


# Identify chapter boundaries and filter selected chapters
def select_chapters(chapters, target_chapters):
    selected_chapters = []

    for i, chapter in enumerate(chapters[:-1]):
        # Extract current chapter information
        current_chapter_title = chapter["title"]
        starting_page = chapter["start_page"]

        # Calculate ending page using the next chapter
        ending_page = chapters[i + 1]["start_page"] - 1

        # Filter relevant chapters
        if current_chapter_title.startswith(target_chapters):
            selected_chapters.append({
                "title": current_chapter_title,
                "start_page": starting_page,
                "end_page": ending_page,
                "total_pages": ending_page - starting_page + 1
            })

    return selected_chapters


# Extract page-level text and metadata
def extract_pages(doc, selected_chapters, source):
    extracted_pages = []

    for chapter in selected_chapters:
        title = chapter["title"]
        start_page = chapter["start_page"]
        end_page = chapter["end_page"]

        for page_number in range(start_page, end_page + 1):
            # Convert one-based page number to zero-based index
            page = doc[page_number - 1]

            # Extract text
            text = page.get_text()

            # Store text and metadata
            extracted_pages.append({
                "content": text,
                "metadata": {
                    "source": source,
                    "title": title,
                    "page_number": page_number
                }
            })

    return extracted_pages


# Main PDF loading function
def load_pdf(pdf_path, target_chapters):
    pdf_path = Path(pdf_path)

    with pymupdf.open(pdf_path) as doc:
        chapters = extract_chapters(doc)

        selected_chapters = select_chapters(
            chapters, target_chapters
        )

        extracted_pages = extract_pages(
            doc, selected_chapters, pdf_path.name
        )

    return extracted_pages


# Test the module independently
if __name__ == "__main__":
    pdf_path = Path("data/raw/postgresql-17.pdf")

    target_chapters = (
        "Chapter 19.",
        "Chapter 20.",
        "Chapter 21."
    )

    extracted_pages = load_pdf(pdf_path, target_chapters)

    print("Total extracted pages:", len(extracted_pages))
    print("First page:", extracted_pages[0]["metadata"])
    print("Last page:", extracted_pages[-1]["metadata"])