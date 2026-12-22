import pymupdf

pdf_path = 'data/raw/postgresql-17.pdf'

doc = pymupdf.open(pdf_path)
# print(doc)
# print("Total pages:",len(doc))
# print("Metadata:", doc.metadata)

# access the first page
page = doc[100]
print("page type",type(page))
print("Page number:", page.number)

# access the text from page
text = page.get_text()
print("Text type:",type(text))
print("Total characters:", len(text))
#print(text)

# extract table of contents
toc = doc.get_toc()
print("TOC type:", type(toc))
print("Total TOC entries:", len(toc))

# display first 20 entries:
for entry in toc[:20]:
    print(entry)

# extract chapter, titles and starting pages
for level,title, page_number in toc:
    title = "".join(title.split())

    if level == 2 and title.startswith("Chapter"):
        print(f"{title}--> Page {page_number}") 

doc.close()