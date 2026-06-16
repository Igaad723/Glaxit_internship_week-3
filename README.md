# Quote Scraping and Data Cleaning # Quote Scraping and Text Cleaning Project

## Introduction

This project was created to understand the basics of web scraping and text preprocessing using Python. The main idea is to collect quotes from a website, clean the collected data, and save it in a format that can be used for further analysis or machine learning tasks.

Instead of putting everything into a single script, the project is divided into three separate files. Each file has its own responsibility, which makes the code easier to understand, maintain, and improve in the future.

---

## Project Structure

```
Project Folder/
│
├── crawler.py
├── utilities.py
├── cleaner.py
│
├── data/
│   ├── crawled_posts.csv
│   └── clean_posts.csv
│
└── README.md
```

---

# About the Files

## 1. crawler.py

This file is responsible for collecting data from the website.

It visits each page of the Quotes to Scrape website, extracts the quote text, removes duplicate entries, and stores the results in a CSV file. It also keeps track of the page number where each quote was found.

### What it does:

* Connects to the website.
* Visits multiple pages automatically.
* Extracts quote text.
* Avoids duplicate quotes.
* Saves the collected data in a CSV file.

### Output:

```
data/crawled_posts.csv
```

---

## 2. utilities.py

This file contains small helper functions used for cleaning text.

Instead of writing the same cleaning code multiple times, these functions can be reused whenever needed.

### Available functions:

* Remove links from text.
* Remove HTML tags.
* Remove emojis and special characters.
* Convert text to lowercase.
* Remove very short sentences.

Keeping these functions in a separate file makes the project more organized and easier to update.

---

## 3. cleaner.py

This file takes the scraped data and performs text cleaning.

It reads the CSV file created by `crawler.py`, uses functions from `utilities.py` to clean the text, and saves the cleaned version as a new CSV file.

### Input:

```
data/crawled_posts.csv
```

### Output:

```
data/clean_posts.csv
```

This approach keeps the original scraped data unchanged while creating a cleaner version for future use.

---

# How the Project Works

The overall workflow is simple:

```
Website
   │
   ▼
crawler.py
   │
   ▼
crawled_posts.csv
   │
   ▼
utilities.py
   │
   ▼
cleaner.py
   │
   ▼
clean_posts.csv
```

First, the data is collected from the website. Then, the text is cleaned and prepared for further processing.

---

# Tools and Libraries Used

This project uses a few popular Python libraries:

### requests

Used to connect to the website and download its content.

### BeautifulSoup

Used to read the HTML structure of the webpage and extract the required information.

### pandas

Used for reading, managing, and saving CSV files.

### re

Used for text cleaning through regular expressions.

### os

Used to create folders and manage file paths.

---

# How to Use the Project

### Step 1

Install the required libraries:

```
pip install requests beautifulsoup4 pandas
```

### Step 2

Run the crawler:

```
python crawler.py
```

This will collect the quotes and create:

```
data/crawled_posts.csv
```

### Step 3

Run the cleaner:

```
python cleaner.py
```

This will clean the text and create:

```
data/clean_posts.csv
```

---

# Sample Output

### Scraped Data

| Text          | Page |
| ------------- | ---- |
| Quote text    | 1    |
| Another quote | 2    |

### Cleaned Data

The cleaned file contains the same information, but unwanted special characters and emojis are removed.

---

# What I Learned

Working on this project gave me practical experience with several important Python concepts.

Some of the things I learned include:

* How web scraping works.
* Sending HTTP requests.
* Extracting information from HTML pages.
* Working with CSV files using pandas.
* Cleaning text data using regular expressions.
* Organizing code into separate modules.
* Building a simple data processing pipeline.

I also learned that dividing a project into smaller files makes the code easier to understand and maintain.

---

# Challenges Faced

While working on this project, I came across a few challenges.

* Understanding the structure of the website before extracting data.
* Handling multiple pages during scraping.
* Making sure duplicate quotes were not stored.
* Cleaning text without affecting useful information.
* Managing input and output files properly.

Most of these issues were solved through testing and small improvements to the code.

---

# Conclusion

This project is a simple but practical example of a data collection and preprocessing pipeline using Python. It starts by collecting data from a website, processes and cleans the text, and produces a dataset that can be used for further analysis.

By separating the work into `crawler.py`, `utilities.py`, and `cleaner.py`, the project stays organized and easy to manage. It also provides a good foundation for learning web scraping, text preprocessing, and basic data handling in Python.
