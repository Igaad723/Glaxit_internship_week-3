# 📝 Quotes Scraper & Cleaner

Welcome! This project is a streamlined Python tool designed to scrape inspirational quotes from Quotes to Scrape, store them locally, and perform automated text cleaning.

It’s built to be simple, modular, and easy to extend—perfect for a foundation in web scraping or NLP preprocessing.

---

## 📂 Project Structure

- **`data/`** — Where the magic happens. Contains `posts.csv` (raw) and `clean_posts.csv` (processed).
- **`data_cleaner/scraper.py`** — The engine that navigates the site and extracts quotes.
- **`data_cleaner/clean.py`** — The pipeline that transforms raw text into a clean format.
- **`data_cleaner/utils.py`** — A Swiss Army knife of text-processing helpers.

---

## 🛠 Getting Started

### Prerequisites
Make sure you have **Python 3.8+** installed.

### Installation
Install the necessary libraries using pip:

```bash
pip install requests beautifulsoup4 pandas
```

## Files & How they work (code references)

- Scraper: [data_cleaner/scraper.py](data_cleaner/scraper.py)
  - Entry: the `scrape()` function. Running the file as a script will call `scrape()` because of the `if __name__ == "__main__":` guard.
  - Pagination: `BASE_URL = "https://quotes.toscrape.com/page/{}/"` and a `while True` loop increments `page` until there are no more quotes or the response is not 200.
  - Extraction: for each page the scraper parses the HTML with `BeautifulSoup` and finds quote blocks (`div` with class `quote`), then extracts the `span` with class `text`.
  - Duplicate prevention: the scraper uses a `seen` set to avoid saving duplicate quote text.
  - Output: creates `data/` (if needed) and writes `data/posts.csv` using `pandas.DataFrame.to_csv`.

- Cleaner: [data_cleaner/clean.py](data_cleaner/clean.py)
  - Reads `data/posts.csv` into a DataFrame.
  - Applies the `remove_emojis` function from `data_cleaner/utils.py` to the `Text` column.
  - Writes the cleaned result to `data/clean_posts.csv`.

- Utilities: [data_cleaner/utils.py](data_cleaner/utils.py)
  - `remove_links(text)`: removes simple http/www links via regex.
  - `remove_html(text)`: strips HTML tags via regex.
  - `remove_emojis(text)`: currently implemented as `re.sub(r'[^\w\s]', '', str(text))` — this removes punctuation and non-word characters (including many emojis).
  - `normalize_text(text)`: lowercases text (returns `text.lower()`).
  - `remove_short(text)`: returns `None` for texts with 3 or fewer words (useful to drop very short items).

## How to run

From the project root, run the scraper then the cleaner.

1. Scrape and save raw quotes:

```bash
python data_cleaner/scraper.py
```

Output: `data/posts.csv` (columns: `Text`, `Page`).

2. Clean the scraped data:

```bash
python data_cleaner/clean.py
```

Output: `data/clean_posts.csv` (the `Text` column has `remove_emojis` applied).

Notes:
- Both scripts assume they are run from the repository root so the relative `data/` path is correct.
- The scraper depends on a reachable `quotes.toscrape.com`. If offline or blocked, `requests.get()` will fail.

## Example

After running the scraper you should see `data/posts.csv` with rows similar to:

```
Text,Page
“The world as we have created it is a process of our thinking...”,1
...
```

After running the cleaner, `data/clean_posts.csv` will contain the same rows but with punctuation and non-word characters removed from the `Text` values (due to `remove_emojis`).

## Troubleshooting & Tips

- If you see empty `data/posts.csv` or `data/clean_posts.csv`, check that the scraper ran successfully and that `requests` received status 200 pages.
- To preserve punctuation instead of removing it, modify `remove_emojis` in [data_cleaner/utils.py](data_cleaner/utils.py) (it currently strips anything matching `[^\w\s]`). Consider more targeted emoji removal strategies or use third-party libraries to detect emojis.
- To enrich cleaning, compose the helpers in `utils.py` (for example, chain `remove_links` → `remove_html` → `normalize_text` → `remove_short`) and call that pipeline from `clean.py`.
