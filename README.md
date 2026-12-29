# 🕷️ Python Web Scraping & Data Collection

A collection of Python projects demonstrating web scraping, automated data extraction, and document generation using different Python libraries.

This repository contains three independent projects that collect information from websites and export the results into CSV and Word documents.

## 🚀 Projects Included

### 1. Book Scraper
Extracts book information from [Books to Scrape](https://books.toscrape.com/).

**Features:**
- Extracts book titles.
- Collects book prices.
- Retrieves availability status.
- Exports collected information into a CSV file.

**Output:** `books.csv`

### 2. IMDb Movies & TV Series Collection
Collects information about selected IMDb movies and TV series using Cinemagoer.

**Features:**
- Retrieves movie and TV series titles.
- Collects release years and IMDb ratings.
- Extracts leading cast members.
- Retrieves available plot summaries.
- Generates a formatted Word document with separate tables.

**Output:** `IMDb_Collection.docx`

### 3. Quotes Scraper
Extracts inspirational quotes from [Quotes to Scrape](https://quotes.toscrape.com/).

**Features:**
- Scrapes quotes across multiple pages.
- Extracts quote text and authors.
- Collects associated tags.
- Organizes results into a Word document.
- Uses formatted headings and author details.

**Output:** `All_Quotes.docx`

## 🛠️ Technologies & Libraries

- Python 3
- Requests
- BeautifulSoup4
- CSV
- Cinemagoer
- python-docx

## 📂 Repository Structure

```text
Python-Web-Scraping-Projects/
│
├── book_scraper.py
├── imdb_collection.py
├── quotes_scraper.py
├── README.md
│
└── assets/
    └── web_scraping_poster.png
```

## ⚙️ Installation

Install the required Python libraries:

```bash
pip install requests beautifulsoup4 cinemagoer python-docx
```

## ▶️ How to Run

Run each project independently:

**Book Scraper**
```bash
python book_scraper.py
```

**IMDb Collection**
```bash
python imdb_collection.py
```

**Quotes Scraper**
```bash
python quotes_scraper.py
```

## 📊 Output Files

| Project | Generated File |
|---|---|
| Book Scraper | books.csv |
| IMDb Collection | IMDb_Collection.docx |
| Quotes Scraper | All_Quotes.docx |

## 🎯 Learning Objectives

- Understanding web scraping fundamentals.
- Sending HTTP requests using Requests.
- Parsing HTML using BeautifulSoup.
- Extracting structured information from websites.
- Working with CSV files.
- Generating Word documents using python-docx.
- Handling exceptions during data collection.
- Automating repetitive data extraction tasks.

## 👨‍💻 Author

**Aashir Rind**

Python Programmer | BSIT Student at University of Sindh

GitHub: [@AashirRind](https://github.com/AashirRind)

---

⭐ If you find these projects useful, consider giving this repository a star!

*Made with Python by Aashir Rind.*