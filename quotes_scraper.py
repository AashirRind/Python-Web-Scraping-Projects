import requests
from bs4 import BeautifulSoup
from docx import Document


base_url = "https://quotes.toscrape.com/page/{}/"

doc = Document()

doc.add_heading("Quotes Collection", level=1)

count = 1

for page in range(1, 11):

    url = base_url.format(page)

    response = requests.get(url)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("div", class_="quote")

        for quote in quotes:

            text = quote.find("span", class_="text").get_text()

            author = quote.find("small", class_="author").get_text()

            tags = quote.find("div", class_="tags").find_all("a")
            tag_list = ", ".join(tag.get_text() for tag in tags)

            # Quote number
            doc.add_heading(f"Quote {count}", level=2)

            # Quote text
            doc.add_paragraph(text)

            # Author (Bold + Italic)
            author_para = doc.add_paragraph()
            author_run = author_para.add_run(author)
            author_run.bold = True
            author_run.italic = True

            # Tags
            doc.add_paragraph("Tags: " + tag_list)

            # Space between quotes
            doc.add_paragraph("")

            count += 1

    else:
        print(f"Failed to scrape page {page}")


doc.save("All_Quotes.docx")

print("Successfully saved", count-1, "quotes in All_Quotes.docx")